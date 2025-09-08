# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring
# pylint: disable=broad-exception-raised
# pylint: disable=broad-exception-caught
# pylint: disable=line-too-long
# pylint: disable=unused-import
import os
import re
import subprocess
import time
import glob
import json
import random
from datetime import datetime, timedelta
from collections.abc import Mapping
import pandas as pd
import pyperclip
from appium import webdriver
from selenium.webdriver.common.action_chains import ActionChains
from selenium.webdriver.common.by import By
from selenium.webdriver.common.keys import Keys
from selenium.webdriver.support import expected_conditions as EC
from selenium.webdriver.support.ui import Select, WebDriverWait
from openpyxl.reader.excel import load_workbook
from percy.snapshot import percy_snapshot
from PyPDF2 import PdfReader
import common
import requestutil
import imagecompareutil


def attach_page(context,pagename):
    all_window_handles = context.driver.window_handles
    pagename = int(re.search(r'\d+', pagename).group())
    if 0 <= (pagename - 1) < len(all_window_handles):
        context.driver.switch_to_window(all_window_handles[int(pagename) - 1])
        return
    for handle in all_window_handles:
        context.driver.switch_to_window(handle)
        page_title = context.driver.title
        if pagename in page_title:
            break
  
        
def buttonaddelementclicked(context):
    try:
        attach_page(context,'New Feature')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"New Feature","AddElementButtonXPATH",context))
    common.click_action(context,"XPATH",xpath)
    
def buttonaddelementselected(context):
    try:
        attach_page(context,'New Feature')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"New Feature","AddElementButtonXPATH",context))
    common.click_action(context,"XPATH",xpath)
    