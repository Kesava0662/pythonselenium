# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring
# pylint: disable=broad-exception-raised
# pylint: disable=broad-exception-caught
# pylint: disable=line-too-long
# pylint: disable=bare-except
# pylint: disable=unnecessary-dunder-call
# pylint: disable=no-member
import datetime
import json
import os
import glob
import random
import re
import string
import time
import xml.etree.ElementTree as ET
import fitz  # PyMuPDF
import requests
import pytesseract
from PIL import Image
from selenium.webdriver import ActionChains, Keys
from selenium.webdriver.common.by import By
from selenium.webdriver.support.select import Select
from selenium.webdriver.support.wait import WebDriverWait
from selenium.webdriver.support import expected_conditions as EC
from yaml import safe_load


def attach_page(context, pagename):
    """This method attaches the specified page by switching to the corresponding browser window."""
    pagename = int(pagename.replace("Page", "")) - 1
    all_window_handles = context.driver.window_handles
    if pagename is not None:
        context.driver.switch_to.window(all_window_handles[pagename])
        return
    for handle in all_window_handles:
        context.driver.switch_to_window(handle)
        page_title = context.driver.title
        if pagename in page_title:
            break


def delete_files(folderpath):
    """this method delete the files"""
    for the_file in os.listdir(folderpath):
        file_path = os.path.join(folderpath, the_file)
        try:
            if os.path.isfile(file_path):
                os.unlink(file_path)
        except Exception as e:
            print(e)


def rename_file(path, filename):
    """this method rename the files"""
    try:
        newfilename = os.path.join(path, filename + datetime.datetime.now().strftime('%Y-%m-%d_%H-%M-%S') + '.png')
        os.rename(os.path.join(path, filename + '.png'), newfilename)
    except WindowsError:
        print('image not found to rename:' + newfilename)


def get_xml_data(file_path, tag_name):
    try:
        tree = ET.parse(file_path)
        root = tree.getroot()
        return root.find(tag_name).text
    except Exception as e:
        raise Exception(e)


def get_data(context, variable):
    """
    Processes the input variable by replacing specific placeholders with ,dynamically generated data,
    such as random numbers, text, emails or copied text/number from a context object.
    Args:
        context: An object containing data sources like yamldata, WebCopiedList, etc.
        variable (str): The variable name or placeholder string to process.
    Returns:
        str: The processed string with dynamic placeholders replaced.
    """
    variable = str(getymlvalue(context.yamldata, variable))
    variable = variable.replace('_empty_', '').replace('_space_', '')
    # Handle @randomnumber_X to generate random numbers of specified digits
    if "@randomnumber_" in variable:
        try:
            num_digits = int(variable.split("_")[1])
            random_number = ''.join(random.choice("0123456789") for _ in range(num_digits))
            variable = variable.replace(f"@randomnumber_{num_digits}", random_number)
        except (IndexError, ValueError):
            random_number = str(random.randint(0, 9999999999)).zfill(10)
            variable = variable.replace("@randomnumber_", random_number)
    # Handle @randomnumber for a general random number with up to 10 digits
    elif "@randomnumber" in variable:
        random_number = str(random.randint(0, 9999999999)).zfill(10)
        variable = variable.replace("@randomnumber", random_number)
    # Handle @randomtext to generate a random string of 7 lowercase letters
    if "@randomtext" in variable:
        random_text = ''.join(random.choice(string.ascii_lowercase) for _ in range(7))
        variable = variable.replace("@randomtext", random_text)
    # Handle @randomemail to generate a random email address
    if "@randomemail" in variable:
        random_text = ''.join(random.choice(string.ascii_lowercase) for _ in range(7))
        digits = ''.join(random.choice(string.digits) for _ in range(3))
        email_prefix = random_text + digits
        variable = variable.replace("@randomemail", email_prefix + "@gmail.com")
    # Special case: If variable ends with @gmail.com and contains @randomtext
    if variable.endswith("@gmail.com") and "@randomtext" in variable:
        random_text = ''.join(random.choice(string.ascii_lowercase) for _ in range(7))
        variable = variable.replace("@randomtext", random_text)
    if "@copiedtext" in variable.lower():
        match = re.search(r"@copiedtext_(\d+)", variable.lower())
        if match:
            index = int(match.group(1))
            variable = context.WebCopiedList[index - 1]
        else:
            variable = context.LabelText
    if "@copiednumber" in variable.lower():
        variable = context.LabelNumber
    # Handle @currentdate with or without a specified format
    if "@currentdate" in variable.lower():
        if "@currentdate_" in variable:
            try:
                format_part = variable.split("@currentdate_")[1]
                date_format = (format_part.replace("dd", "%d")
                               .replace("mm", "%m")
                               .replace("yyyy", "%Y")
                               .replace("yy", "%y"))
                current_date = datetime.now().strftime(date_format)
                variable = variable.replace(f"@currentdate_{format_part}", current_date)
            except (IndexError, ValueError):
                current_date = datetime.now().strftime("%Y-%m-%d")
                variable = variable.replace("@currentdate_", current_date)
        else:
            current_date = datetime.now().strftime("%Y-%m-%d")
            variable = variable.replace("@currentdate", current_date)

    return variable


def getymlvalue(data, key):
    """
    Retrieves the value associated with a given key from a YAML-formatted string.
    Args:
        data (str): A YAML-formatted string.
        key (str): The key whose value needs to be retrieved.
    Returns:
        str: The value corresponding to the key, or the key itself if not found or an error.
    """
    try:
        data = safe_load(data)
        value = data.get(key)
        if value is None:
            return key
        else:
            return value
    except Exception as e:
        return key

def getymlobjectrepositoryvalue(data, node, key, context):
    """
    Retrieves a value from a specified node and key in a YAML-formatted string.
    Args:
        data (str): A YAML-formatted string.
        node (str): The top-level key (node) under which to look for the sub-key.
        key (str): The key within the node whose value is to be retrieved.
    Returns:
        str: The value corresponding to the node and key, or the key itself if not found or on error.
    """
    try:
        data = safe_load(data)
        if node == "":
            value = data[key]
        else:
            value = data[node][key]
        if value is None:
            value = key
    except Exception as e:
        print(e)
        value = key
    context.xpath = value
    context.XPathKey = node + "." + key
    return value


def getobjectrepositoryvalue(data, key):
    """
    Retrieves the value associated with a given key from an object repository stored in a YAML-formatted string.
    Args:
        data (str): A YAML-formatted string representing the object repository.
        key (str): The key whose value needs to be retrieved.
    Returns:
        str: The value associated with the key, or the key itself if not found or on error.
    """
    try:
        data = safe_load(data)
        value = data[key]
        if value is None:
            return key
        else:
            return value
    except Exception:
        return key


def getframes(context, xpath):
    """
    Switches to the appropriate iframe based on the provided XPath.The XPath may contain a frame name/id using the
    format: "element_xpath||frame_name".This function resets the driver to the default content and switches to the given frame.
    Args:
        context: Test context containing the WebDriver instance.
        xpath (str): XPath string, possibly with frame info.
    Returns:
        str: Cleaned XPath without the frame reference.
    """
    try:
        context.driver.switch_to.default_content()
        if (xpath.find("||")) != -1:
            split_xpath = xpath.split("||")
            context.driver.switch_to.frame(split_xpath[1])
            return split_xpath[0]
        else:
            context.driver.switch_to.default_content()
            return xpath
    except Exception as e:
        raise Exception(e)


def webElement(context, identificationtype, xpath):
    """
    Fetches a single web element using the provided locator strategy and path. Supports 'xpath', 'id', and
    also handles shadow DOM elements.
    Args:
        context: Test context with WebDriver instance.
        identificationtype (str): Locator type (e.g., 'xpath', 'id').
        xpath (str): The locator or JavaScript path for shadow DOM.
    Returns:
        WebElement or shadow DOM object.
    """
    if "shadowRoot" in xpath:
        locator = f"return {xpath}"
        return context.driver.execute_script(locator)
    elif identificationtype.upper() == "xpath".upper():
        return context.driver.find_element(By.XPATH, xpath)
    elif identificationtype.upper() == "id".upper():
        return context.driver.find_element(By.ID, xpath)


def webElements(context, identificationtype, xpath):
    """
    Fetches multiple web elements using the given locator strategy.
    Args:
        context: Test context with WebDriver instance.
        identificationtype (str): Locator type (e.g., 'xpath', 'id').
        xpath (str): Locator to find matching elements.
    Returns:
        list: List of matching WebElements.
    """
    if identificationtype.upper() == "xpath".upper():
        return context.driver.find_elements(By.XPATH, xpath)
    elif identificationtype.upper() == "id".upper():
        return context.driver.find_elements(By.ID, xpath)

def get_text(element):
    """
    Retrieves visible or accessible text from a web element. Falls back to checking 'value', 'placeholder', or
    'data-value' attributes if `.text` is empty.
    Args:
        element (WebElement): The Selenium WebElement to extract text from.
    Returns:
        str: Extracted text content or attribute value.
    """
    text = element.text
    if not text:
        text = element.get_attribute("value")
    if not text:
        text = element.get_attribute("placeholder")
    if not text:
        text = element.get_attribute("data-value")
    return text


def store_element_in_json(xpath, element_html):
    """
    Stores or updates a web element's locator and HTML content in a JSON file.
    If the locator already exists in the file, it updates the target HTML only if it's different
    or missing. Otherwise, it appends the new locator-target pair.
    Args:
        xpath (str): The XPath locator of the element.
        element_html (str): The HTML string of the element.
    """
    json_file_path = os.path.join(os.getcwd(), "steps", "htmlElement.json")
    new_data = {
        "locator": xpath,
        "target": element_html
    }
    try:
        os.makedirs(os.path.dirname(json_file_path), exist_ok=True)
        existing_data = []
        if os.path.exists(json_file_path) and os.path.getsize(json_file_path) > 0:
            with open(json_file_path, 'r') as file:
                try:
                    existing_data = json.load(file)
                    if not isinstance(existing_data, list):
                        existing_data = [existing_data]
                except json.JSONDecodeError:
                    existing_data = []
        updated = False
        for entry in existing_data:
            if entry.get("locator") == xpath:
                if "target" not in entry or not entry["target"]:
                    entry["target"] = element_html
                elif entry.get("target") != element_html:
                    entry["target"] = element_html
                else:
                    print("Same locator and target found. No update needed.")
                updated = True
                break

        if not updated:
            existing_data.append(new_data)
        for entry in existing_data:
            if "target" in entry and isinstance(entry["target"], str):
                entry["target"] = entry["target"].replace('"', "'")
        with open(json_file_path, 'w') as file:
            json.dump(existing_data, file, indent=4)
    except Exception as e:
        print(f" An error occurred: {str(e)}")


def get_tooltip(element):
    """
    Retrieves the tooltip text from an element by checking its attributes or child elements
    Args:
        element (WebElement): The Selenium WebElement to extract tooltip text from.
    Returns:
        str: The tooltip text if found, otherwise the element's text.
    """
    attributes = ["alt", "title", "data-original-title", "id", "uib-tooltip", "mattooltip"]
    for attr in attributes:
        tool_tip_text = element.get_attribute(attr)
        if tool_tip_text:
            return tool_tip_text
    try:
        tooltip_text = element.find_element(By.XPATH, ".//*[text()]").text
        if tooltip_text and tooltip_text.strip():
            return tooltip_text
    except Exception as e:
        print(f"Error retrieving tooltip text: {e}")
    return element.text


def click_and_hold_and_release(context, identificationtype, xpath):
    """
    Performs a click-and-hold on the first element and releases it on the second element.
    The XPath should include two parts separated by '**' indicating the source and target elements.
    Args:
        context: The test context containing WebDriver and timeout configs.
        identificationtype (str): The method to locate elements (e.g., 'xpath', 'id').
        xpath (str): Combined XPath string in format "source_xpath**target_xpath".
    """
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            split_xpath = xpath.split("**")
            element1 = webElement(context, identificationtype, split_xpath[0])
            element2 = webElement(context, identificationtype, split_xpath[1])
            try:
                actions = ActionChains(context.driver)
                actions.click_and_hold(element1 ).move_to_element(element2).release().perform()
                context.eachStepMessage.append("Clicked and hold and released")
                time.sleep(2)
                break
            except :
                raise Exception(f"Drag and drop horizontally unsuccessful")
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to enter drag and drop. XPath: {xpath}")


def click_action(context, identificationtype, xpath):
    """
    Attempts to click an element using standard click or JavaScript fallback.
    Args:
        context: The test context with WebDriver and configuration.
        identificationtype (str): The locator type (e.g., 'xpath', 'id').
        xpath (str): XPath of the element to be clicked.
    """
    i = 0
    xpath = getframes(context, xpath)
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                element.click()
                break
            except:
                context.driver.execute_script("arguments[0].click()", element)
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click on element , XPath is:", xpath)


def entered_text(context, valuetobeenter, identificationtype, xpath):
    """
    Enters the specified text into a text box identified by the given XPath.
    Args:
        context: The test context with WebDriver and input data.
        valuetobeenter (str): The key for value to be entered (supports dynamic data).
        identificationtype (str): The locator type ('xpath', 'id').
        xpath (str): XPath of the text input field.
    """
    valuetobeenter = str(get_data(context, valuetobeenter))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            element.send_keys(valuetobeenter)
            context.eachStepMessage.append('Entered Value is : ' + valuetobeenter)
            break
        except:
            context.eachStepMessage.append("Unable to enter Value")
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to enter {valuetobeenter} in Text Box")


def clear_and_enter_text(context, texttobeentered, identificationtype, xpath):
    """ Clears existing text in an input field and enters new text. """
    texttobeentered = str(get_data(context, texttobeentered))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            element.send_keys(Keys.CONTROL + "a")
            element.send_keys(Keys.DELETE)
            time.sleep(1)
            element.send_keys(texttobeentered)
            context.eachStepMessage.append('Entered Value is : ' + texttobeentered)
            break
        except:
            context.eachStepMessage.append("Unable to clear and enter Value")
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to enter {texttobeentered} in Text Box")


def scroll_and_enter_text(context, texttobeentered, identificationtype, xpath):
    """This method scrolls to the specified element and enters the given text"""
    texttobeentered = str(get_data(context, texttobeentered))
    i = 0
    xpath = getframes(context, xpath)
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                element.send_keys(texttobeentered)
                context.eachStepMessage.append('Entered Value is : ' + texttobeentered)
                break
            except:
                actions = ActionChains(context.driver)
                actions.move_to_element(element).perform()
                element.send_keys(texttobeentered)
                context.eachStepMessage.append('Entered Value is : ' + texttobeentered)
                break
        except:
            context.eachStepMessage.append("Unable to scroll and enter Value")
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to enter {texttobeentered} in Text Box , XPath is : ", xpath)


def scroll_and_clear_enter_text(context, texttobeentered, identificationtype, xpath):
    """This method scrolls to the specified element, clears its existing text, and enters the new text"""
    texttobeentered = str(get_data(context, texttobeentered))
    xpath = getframes(context, xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                element.send_keys(Keys.CONTROL + "a")
                element.send_keys(Keys.DELETE)
                time.sleep(1)
                element.send_keys(texttobeentered)
                context.eachStepMessage.append('Entered Value is : ' + texttobeentered)
                break
            except:
                actions = ActionChains(context.driver)
                actions.move_to_element(element).perform()
                element.send_keys(Keys.CONTROL + "a")
                element.send_keys(Keys.DELETE)
                time.sleep(1)
                element.send_keys(texttobeentered)
                context.eachStepMessage.append('Entered Value is : ' + texttobeentered)
                break
        except:
            context.eachStepMessage.append("Unable to scroll and clear and enter Value")
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to enter {texttobeentered} in Text Box , XPath is : " + xpath)


def verify_content(context, datavalue, identificationtype, xpath):
    """This method verifies that the content of a label matches the expected value"""
    i = 0
    datavalue = str(get_data(context, datavalue))
    xpath = getframes(context, xpath)
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            web_element = webElement(context, identificationtype, xpath)
            element = get_text(web_element)
            context.ElementHtml = web_element.get_attribute("outerHTML")
            store_element_in_json(xpath, context.ElementHtml)
            context.eachStepMessage.append('Actual Value is : ' + element + " Expected Values is : " + datavalue)
            if element.find(str(datavalue)) != -1:
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(("Unable to verify element , XPath is:", xpath))


def is_element_present(context, param):
    """
    Checks if any element containing the specified text is present on the page.
    Args:
        context: The test context.
        param (str): The partial text to search for element
    Returns:
        bool: True if found, False otherwise.
    """
    i = 0
    xpath = "//*[contains(text(),'" + param + "')]"
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = context.driver.find_elements(By.XPATH, xpath)
            if len(elements) > 0:
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify on element")


def scroll_and_click(context, identificationtype, xpath):
    """This method will scroll and click the element"""
    i = 0
    xpath = getframes(context, xpath)
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                element.click()
                break
            except:
                actions = ActionChains(context.driver)
                actions.move_to_element(element).perform()
                element.click()
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to Scroll To The Element", xpath)


def remove_all_items(context, xpath):
    """This method removes items from a page based on the provided XPath"""
    i = 0
    if xpath in '**':
        splitxpath = xpath.split('**')
        while i < int(context.MaximumTimeInSecondsToWaitForControl):
            try:
                element_locator1 = (By.XPATH, splitxpath[0])
                element1 = WebDriverWait(context.driver, 8).until(EC.visibility_of_element_located(element_locator1))
                element1.click()
                element_locator2 = (By.XPATH, splitxpath[1])
                element2 = WebDriverWait(context.driver, 8).until(EC.visibility_of_element_located(element_locator2))
                element2.click()
                context.eachStepMessage.append("Removed all items")
            except:
                break
    else:
        while i < int(context.MaximumTimeInSecondsToWaitForControl):
            try:
                element_locator = (By.XPATH, xpath)
                element = WebDriverWait(context.driver, 8).until(EC.visibility_of_element_located(element_locator))
                element.click()
                context.eachStepMessage.append("Removed all items")
            except:
                break


def copied_number(context, identificationtype, xpath):
    """This method copies a numeric value from an element's text"""
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            param = element.text
            if param.find(".") != -1:
                split_prices = param.split('.')
                context.LabelNumber = re.sub(r'\D', '', split_prices[0])
                context.eachStepMessage.append('Copied Number : ' + context.LabelNumber)
                break
            else:
                context.LabelNumber = re.sub(r'\D', '', param)
                context.eachStepMessage.append('Copied Number : ' + context.LabelNumber)
                break
        except Exception:
            context.eachStepMessage.append('Failed to copy Number')
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("not able to copy the value , XPath is :", xpath)


def verify_copied_number(context, identificationtype, xpath):
    """This method verifies if the number extracted from an element matches the previously copied number stored in context.LabelNumber"""
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            variable = element.text
            if variable.find(".") != -1:
                split_prices = variable.split('.')
                actual_number = re.sub(r'\D', '', split_prices[0])
                context.eachStepMessage.append('Actual Number : ' + actual_number + " Expected Number : " + context.LabelNumber)
                if int(context.LabelNumber) == int(actual_number):
                    return True
                return False
            else:
                actual_number = re.sub(r'\D', '', variable)
                context.eachStepMessage.append('Actual Number : ' + actual_number + " Expected Number : " + context.LabelNumber)
                if int(context.LabelNumber) == int(actual_number):
                    return True
                return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            return False


def copied_text(context, identificationtype, xpath):
    """this method copy the text of the element"""
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            xpath = getframes(context, xpath)
            try:
                element = webElement(context, identificationtype, xpath)
                context.LabelText = get_text(element)
                context.eachStepMessage.append('Copied Text : ' + context.LabelText)
                context.WebCopiedList.append(context.LabelText)
                break
            except:
                selectlist = Select(context.driver.find_element(By.XPATH, xpath))
                context.LabelText = selectlist.first_selected_option.text
                context.eachStepMessage.append('Copied Text : ' + context.LabelText)
                context.WebCopiedList.append(context.LabelText)
                break
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("not able to copy the value , XPath is : ", xpath)


def verify_copied_text(context, identificationtype, xpath):
    """This method verifies if the text of an element or the selected option in a dropdown matches the previously copied text stored"""
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            context.ElementHtml = element.get_attribute("outerHTML")
            store_element_in_json(xpath, context.ElementHtml)
            actual_text = get_text(element)
            context.eachStepMessage.append('Actual Text : ' + actual_text + " Expected Text : " + context.LabelText)
            if str(actual_text).find(context.LabelText) != -1:
                return True
        except Exception:
            selectlist = Select(webElement(context, identificationtype, xpath))
            variable = selectlist.first_selected_option.text
            context.eachStepMessage.append('Actual Text : ' + variable + " Expected Text : " + context.LabelText)
            if variable in context.LabelText:
                return True
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            return False


def verify_text_from_image(context, node, xpath, datavalue):
    """This method takes a screenshot, extracts text from the image, and verifies if the extracted text matches the expected value"""
    i = 0
    datavalue = str(getymlvalue(context.yamldata, get_data(context,datavalue)))
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            random_number = random.randint(0, 9999)
            file_name = f"screenshot_{random_number}.png"
            context.driver.save_screenshot(file_name)
            pytesseract.pytesseract.tesseract_cmd = r'C:\Program Files\Tesseract-OCR\tesseract.exe'
            image = Image.open(file_name)
            text = pytesseract.image_to_string(image)
            if datavalue in text:
                os.remove(file_name)
                return True
            else:
                os.remove(file_name)
                return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify text in the Image")


def scroll_and_check(context, identificationtype, xpath):
    """This method scrolls to a web element, clicks it if it's not already selected, and handles scrolling"""
    xpath = getframes(context, xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                if not element.is_selected():
                    element.click()
                    context.eachStepMessage.append('Scrolled and checked checkbox')
                break
            except:
                actions = ActionChains(context.driver)
                actions.move_to_element(element).perform()
                if not element.is_selected():
                    context.eachStepMessage.append('Scrolled and checked checkbox')
                    element.click()
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to Scroll To The Element", xpath)


def scroll_and_uncheck(context, identificationtype, xpath):
    """This method scrolls to a web element and unchecks it if it is selected"""
    xpath = getframes(context, xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identificationtype, xpath)
            try:
                context.driver.execute_script("arguments[0].scrollIntoView(true);", element)
                if element.is_selected():
                    context.eachStepMessage.append('Scrolled and unchecked checkbox')
                    element.click()
                break
            except:
                actions = ActionChains(context.driver)
                actions.move_to_element(element).perform()
                if element.is_selected():
                    context.eachStepMessage.append('Scrolled and unchecked checkbox')
                    element.click()
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to Scroll To The Element", xpath)


def file_upload(context, param, identification, xpath):
    """This method uploads a file by sending its path to a web element"""
    xpath = getframes(context, xpath)
    i = 0
    param = get_data(context, param)
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = webElement(context, identification, xpath)
            if os.path.isabs(param):
                element.send_keys(param)
                break
            else:
                current_directory = os.getcwd()
                file_path = os.path.join(current_directory, param)
                element.send_keys(file_path)
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform fileupload", xpath)

def read_pdf(context, url, text):
    """ Reads a PDF from a URL and checks if a specific text is present within the PDF content."""
    try:
        response = requests.get(url)
        response.raise_for_status()
        pdf_document = fitz.open(stream=response.content, filetype="pdf")
        extracted_text = ""
        for page in pdf_document:
            extracted_text += page.get_text()
        if text in extracted_text:
            context.eachStepMessage.append(f"PDF content : {extracted_text} , Expected content : {text}")
            return True
    except requests.RequestException as req_err:
        print(f"Request error: {req_err}")
    except Exception as e:
        print(f"Error: {e}")
    return False



def verify_downloaded_file(context, file_path):
    """ Verifies if a file with the expected extension is downloaded recently."""
    if 'Extention' in file_path:
        file_type = file_path.split("_")[1]
        path = os.getcwd()
        files = glob.glob(os.path.join(path, "*.*"))
        if files:
            # Sort files by modification time in descending order
            files.sort(key=lambda x: os.path.getmtime(x), reverse=True)
            file_extension = os.path.splitext(files[0])[1][1:]
            if file_extension == file_type:
                context.eachStepMessage.append(f'Actual value is : {file_extension} Expected value is : {file_type}')
                return True
        return False


def scroll_verify_tooltip(context, info_xpath, mousehover_xpath):
    """ Scrolls the page and verifies if a tooltip is displayed upon hovering."""
    context.driver.execute_script("window.scrollTo(0, 0)")
    time.sleep(2)
    for i in range(10):
        scroll_height = (i + 1) * 100
        context.driver.execute_script(f"window.scrollTo(0, {scroll_height})")
        time.sleep(1)
        try:
            hover_element = context.driver.find_element(By.XPATH, info_xpath)
            if hover_element.is_displayed():
                actions = ActionChains(context.driver)
                actions.move_to_element(hover_element).perform()
                time.sleep(1)
                tooltip_element = context.driver.find_element(By.XPATH, mousehover_xpath)
                if tooltip_element.is_displayed():
                    break
        except Exception:
            pass
