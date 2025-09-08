FROM python:3.11-slim-bullseye

WORKDIR /app

# ----------------------
# System dependencies
# ----------------------
RUN dpkg --add-architecture i386 && \
    apt-get update && apt-get install -y --no-install-recommends \
    wget curl unzip gnupg xvfb x11-utils xauth fonts-liberation \
    libasound2 libnss3 libxss1 libappindicator3-1 libatk-bridge2.0-0 \
    libatk1.0-0 libdrm2 libgbm1 libgtk-3-0 libxkbcommon0 libxcomposite1 \
    libxdamage1 libxrandr2 libxtst6 python3 python3-pip python3-tk \
    python3-dev pkg-config default-libmysqlclient-dev build-essential \
    libssl-dev software-properties-common gnupg2 winbind cabextract \
    mono-complete p7zip-full && \
    rm -rf /var/lib/apt/lists/*

# ----------------------
# Install WineHQ stable
# ----------------------
RUN mkdir -pm755 /etc/apt/keyrings && \
    wget -O /etc/apt/keyrings/winehq-archive.key https://dl.winehq.org/wine-builds/winehq.key && \
    wget -NP /etc/apt/sources.list.d/ https://dl.winehq.org/wine-builds/debian/dists/bullseye/winehq-bullseye.sources && \
    apt-get update && apt-get install -y --no-install-recommends winehq-stable wine64 wine32 && \
    rm -rf /var/lib/apt/lists/*

# ----------------------
# Install winetricks manually
# ----------------------
RUN wget https://raw.githubusercontent.com/Winetricks/winetricks/master/src/winetricks -O /usr/local/bin/winetricks && \
    chmod +x /usr/local/bin/winetricks

# ----------------------
# Setup Wine prefix + runtimes
# ----------------------
ENV WINEARCH=win64
ENV WINEPREFIX=/root/.wine64
RUN wineboot --init && \
    xvfb-run -a winetricks -q dotnet48 vcrun2015 corefonts msxml6

# ----------------------
# Install Google Chrome
# ----------------------
RUN mkdir -p /etc/apt/keyrings && \
    curl -fsSL https://dl.google.com/linux/linux_signing_key.pub | tee /etc/apt/keyrings/google.asc && \
    echo "deb [arch=amd64 signed-by=/etc/apt/keyrings/google.asc] http://dl.google.com/linux/chrome/deb/ stable main" \
    > /etc/apt/sources.list.d/google-chrome.list && \
    apt-get update && apt-get install -y google-chrome-stable && \
    rm -rf /var/lib/apt/lists/*

# ----------------------
# Install ChromeDriver matching Chrome
# ----------------------
RUN CHROME_VERSION=$(google-chrome --version | grep -oP '\d+\.\d+\.\d+' | head -1) && \
    CHROMEDRIVER_VERSION=$(curl -s "https://googlechromelabs.github.io/chrome-for-testing/LATEST_RELEASE_${CHROME_VERSION%%.*}") && \
    wget -q https://storage.googleapis.com/chrome-for-testing-public/${CHROMEDRIVER_VERSION}/linux64/chromedriver-linux64.zip && \
    unzip chromedriver-linux64.zip -d /usr/local/bin/ && \
    mv /usr/local/bin/chromedriver-linux64/chromedriver /usr/local/bin/chromedriver && \
    chmod +x /usr/local/bin/chromedriver && \
    rm -rf chromedriver-linux64*

# ----------------------
# Python dependencies
# ----------------------
COPY requirements.txt .
RUN pip install --upgrade pip && \
    pip install --no-cache-dir -r requirements.txt

# ----------------------
# Project files
# ----------------------
COPY . .

# ----------------------
# Reports directory
# ----------------------
RUN mkdir -p /app/TestReports && chmod -R 777 /app/TestReports

# ----------------------
# Default command: Run tests + reports
# ----------------------
CMD bash -c '\
    TIMESTAMP=$(date +%Y-%m-%d_%H-%M-%S) && \
    REPORT_DIR=/app/TestReports/TestReport_$TIMESTAMP && \
    mkdir -p $REPORT_DIR && chmod -R 777 $REPORT_DIR && \
    echo "📂 Reports will be stored in: $REPORT_DIR" && \
    xvfb-run --auto-servernum --server-args="-screen 0 1920x1080x24" \
      behave -f allure_behave.formatter:AllureFormatter \
             -o $REPORT_DIR \
             -f pretty /app/features --tags=@test001 || true; \
    echo "▶ Running algoReport.exe with mono..."; \
    xvfb-run -a mono /app/algoReport.exe || echo "⚠️ algoReport.exe failed"; \
    echo "▶ Running pdfReport.exe with wine64..."; \
    xvfb-run -a wine64 /app/pdfReport.exe $REPORT_DIR/report.html || echo "⚠️ pdfReport.exe failed"; \
    echo "✅ Tests finished. Container will stay alive..."; \
    tail -f /dev/null \
'
