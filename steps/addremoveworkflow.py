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
  
        
def buttondeletecommonbuttoncopiedcount(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            links = common.webElements(context,"XPATH",xpath)
            context.LabelNumber = len(links)
            context.eachStepMessage.append('Copied count is : ' + str(context.LabelNumber))
            break
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("unable to Perform this copied count",xpath)
    
def buttondeletecommonbuttonclickbyindex(context,var_var2):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context)) 
    xpath = common.getframes(context,xpath)
    index = str(common.get_data(context,var_var2))
    index = int(index)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if 0 <= index < len(elements):
                elements[index].click()
                context.eachStepMessage.append('Clicked by index '+str(index))
                break
            else:
                context.eachStepMessage.append("Index {index} is out of range for the list of elements.")
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click by index to the element , XPath is:", xpath)
     
def buttondeletecommonbuttoncopiedlist(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context))
    i = 0 
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.WebCopiedList = [element.text for element in elements]
            context.eachStepMessage.append('Copied List : ' + str(context.WebCopiedList))
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform copied list, XPath is :",xpath)
    
def buttondeletecommonbuttonclickbylastindex(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context))
    xpath = common.getframes(context,xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath) 
            if elements:
                last_element = elements[-1]
                last_element.click()
                context.eachStepMessage.append("Clicked by last index")
            else:
                print("No elements found with the specified selector")
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform click by last index, XPath is :",xpath)
    
def buttondeletecommonbuttonclickrandom(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if elements:
                random_element = random.choice(elements)
                random_element.click()
                context.eachStepMessage.append("Clicked on random element "+str(random_element.text))
                break
            else:
                context.eachStepMessage.append("No elements founds")
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click on the random element , XPath is:", xpath)
  
def buttondeletecommonbuttonclickuntilnotvisible(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_buttonButtonXPATH",context))
    element_locator = (By.XPATH, xpath)
    while True:
        try:
            element = WebDriverWait(context.driver, 20).until(EC.visibility_of_element_located(element_locator))
            element.click()
            break
        except:
            break
    
def imagedeletecommonimgclickrandom(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_imgImageXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if elements:
                random_element = random.choice(elements)
                random_element.click()
                context.eachStepMessage.append("Clicked on random element "+str(random_element.text))
                break
            else:
                context.eachStepMessage.append("No elements founds")
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click on the random element , XPath is:", xpath)
  
def labeldeletecommonlabelverifycopiedcount(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_labelLabelXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.eachStepMessage.append('Actual value is :' + str(len(elements)) + ' Excepted value is :' + str(context.LabelNumber))
            if len(elements) == int(context.LabelNumber):
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform verify copied count, XPath is :",xpath)
    
def labeldeletecommonlabelcopiedcount(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_labelLabelXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            links = common.webElements(context,"XPATH",xpath)
            context.LabelNumber = len(links)
            context.eachStepMessage.append('Copied count is : ' + str(context.LabelNumber))
            break
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("unable to Perform this copied count",xpath)
    
def labeldeletecommonlabelverifycontentincolumn(context,var_vardelete):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_labelLabelXPATH",context))
    param = str(common.get_data(context,var_vardelete))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            text_list = [element.text for element in elements]
            if param in text_list:
                context.eachStepMessage.append("verified content in column : "+ str(param))
                return True
            context.eachStepMessage.append("Content not found ")
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify content in column",xpath)
    
def labeldeletecommonlabelclickbylastindex(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_labelLabelXPATH",context))
    xpath = common.getframes(context,xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath) 
            if elements:
                last_element = elements[-1]
                last_element.click()
                context.eachStepMessage.append("Clicked by last index")
            else:
                print("No elements found with the specified selector")
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform click by last index, XPath is :",xpath)
    
def labeldeletecommonlabelcopiedlist(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_labelLabelXPATH",context))
    i = 0 
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.WebCopiedList = [element.text for element in elements]
            context.eachStepMessage.append('Copied List : ' + str(context.WebCopiedList))
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform copied list, XPath is :",xpath)
    
def linkdeletecommonlinkverifycount(context,var_var15):
    try:
        attach_page(context,'Add Remove')
    except:
        pass 
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    param = str(common.get_data(context,var_var15))  
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            length = len(elements)
            context.eachStepMessage.append("Verified count is : "+str(length))
            if length == int(param):
                return True
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to find element xpath is, {xpath}")
    
def linkdeletecommonlinkcopiedcount(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            links = common.webElements(context,"XPATH",xpath)
            context.LabelNumber = len(links)
            context.eachStepMessage.append('Copied count is : ' + str(context.LabelNumber))
            break
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("unable to Perform this copied count",xpath)
    
def linkdeletecommonlinkverifycopiedcount(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.eachStepMessage.append('Actual value is :' + str(len(elements)) + ' Excepted value is :' + str(context.LabelNumber))
            if len(elements) == int(context.LabelNumber):
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform verify copied count, XPath is :",xpath)
    
def linkdeletecommonlinkverifyrecordsdisplayed(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.eachStepMessage.append("Actual output: Record Displayed count is : " + str(len(elements)) + ", Expected output : Record Displayed count should be greater than 0.")
            if len(elements) > 0:
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform verify records displayed, XPath is :",xpath)
    
def linkdeletecommonlinkverifycontentincolumn(context,var_vardelete):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    param = str(common.get_data(context,var_vardelete))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            text_list = [element.text for element in elements]
            if param in text_list:
                context.eachStepMessage.append("verified content in column : "+ str(param))
                return True
            context.eachStepMessage.append("Content not found ")
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify content in column",xpath)
    
def linkdeletecommonlinkcopiedlist(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    i = 0 
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.WebCopiedList = [element.text for element in elements]
            context.eachStepMessage.append('Copied List : ' + str(context.WebCopiedList))
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform copied list, XPath is :",xpath)
    
def linkdeletecommonlinkclickbyindex(context,var_var4):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context)) 
    xpath = common.getframes(context,xpath)
    index = str(common.get_data(context,var_var4))
    index = int(index)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if 0 <= index < len(elements):
                elements[index].click()
                context.eachStepMessage.append('Clicked by index '+str(index))
                break
            else:
                context.eachStepMessage.append("Index {index} is out of range for the list of elements.")
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click by index to the element , XPath is:", xpath)
     
def linkdeletecommonlinkclickbylastindex(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    xpath = common.getframes(context,xpath)
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath) 
            if elements:
                last_element = elements[-1]
                last_element.click()
                context.eachStepMessage.append("Clicked by last index")
            else:
                print("No elements found with the specified selector")
            break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform click by last index, XPath is :",xpath)
    
def linkdeletecommonlinkcopyavailablerecords(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))    
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            list_test = len(common.webElements(context,"XPATH",xpath))
            context.LabelNumber = str(list_test)
            context.eachStepMessage.append("No of Copy available record is : " + str(list_test))
            break
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("xpath is :",xpath)
    
def linkdeletecommonlinkclickrandom(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if elements:
                random_element = random.choice(elements)
                random_element.click()
                context.eachStepMessage.append("Clicked on random element "+str(random_element.text))
                break
            else:
                context.eachStepMessage.append("No elements founds")
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to click on the random element , XPath is:", xpath)
  
def linkdeletecommonlinkclickuntilnotvisible(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_linkLinkXPATH",context))
    element_locator = (By.XPATH, xpath)
    while True:
        try:
            element = WebDriverWait(context.driver, 20).until(EC.visibility_of_element_located(element_locator))
            element.click()
            break
        except:
            break
    
def textboxdeletecommontbverifycount(context,var_vardeleteCommontb1):
    try:
        attach_page(context,'Add Remove')
    except:
        pass 
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_TBTextBoxXPATH",context))
    param = str(common.get_data(context,var_vardeleteCommontb1))  
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            length = len(elements)
            context.eachStepMessage.append("Verified count is : "+str(length))
            if length == int(param):
                return True
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(f"Unable to find element xpath is, {xpath}")
    
def textboxdeletecommontbverifyrecordslessthangivencount(context,var_vardeleteCommontb2):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_TBTextBoxXPATH",context))
    param = str(common.get_data(context,var_vardeleteCommontb2))
    i = 0 
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.eachStepMessage.append('Actual value is :' + str(len(elements)) + ' Excepted value is :' + param)
            if len(elements) < int(param):
                return True
            return False
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform verify records less than given count, XPath is :",xpath)
    
def textboxdeletecommontbverifymatchingrecords(context,var_vardeleteCommontb3):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_TBTextBoxXPATH",context))    
    param = str(common.get_data(context,var_vardeleteCommontb3))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            context.eachStepMessage.append("Actual Values is : " + str(len(elements)) + " Excepted values is : " + param)
            if len(elements) == int(param):
                return True
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to perform verify matching records, XPath is :",xpath)
  
def textboxdeletecommontbverifycontentincolumn(context,var_vardeleteCommontb4):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_TBTextBoxXPATH",context))
    param = str(common.get_data(context,var_vardeleteCommontb4))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            text_list = [element.text for element in elements]
            if param in text_list:
                context.eachStepMessage.append("verified content in column : "+ str(param))
                return True
            context.eachStepMessage.append("Content not found ")
            return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify content in column",xpath)
    
def textboxdeletecommontbverifycontentnotdisplayedincolumn(context,var_vardeleteCommontb5):
    try:
        attach_page(context,'Add Remove')
    except:
        pass
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Deletecommon_TBTextBoxXPATH",context))
    param = str(common.get_data(context,var_vardeleteCommontb5))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            elements = common.webElements(context,"XPATH",xpath)
            if len(elements) == 0:
                context.eachStepMessage.append("verified content not displayed in column")
                return True
            else:
                text_list = [element.text for element in elements]
                if not param in text_list:
                    context.eachStepMessage.append("verified content not displayed in column")
                    return True
                return False
        except Exception:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Unable to verify date format",xpath)
    
def buttonrefreshubuttonrefreshuntil(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass    
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Refresh_U_buttonButtonXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = common.webElement(context,"XPATH",xpath)
            if element.is_displayed():
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
            context.driver.refresh()
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Element is not found")
    
def imagerefreshuimgrefreshuntil(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass    
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Refresh_U_imgImageXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = common.webElement(context,"XPATH",xpath)
            if element.is_displayed():
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
            context.driver.refresh()
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Element is not found")
    
def labelrefreshulabelrefreshuntil(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass    
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Refresh_U_labelLabelXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = common.webElement(context,"XPATH",xpath)
            if element.is_displayed():
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
            context.driver.refresh()
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Element is not found")
    
def linkrefreshulinkrefreshuntil(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass    
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Refresh_U_linkLinkXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = common.webElement(context,"XPATH",xpath)
            if element.is_displayed():
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
            context.driver.refresh()
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Element is not found")
    
def pagerefreshupagerefreshuntil(context):
    try:
        attach_page(context,'Add Remove')
    except:
        pass    
    xpath = str(common.getymlobjectrepositoryvalue(context.yamldataobject,"Add Remove","Refresh_U_pagePageXPATH",context))
    i = 0
    while i < int(context.MaximumTimeInSecondsToWaitForControl):
        try:
            element = common.webElement(context,"XPATH",xpath)
            if element.is_displayed():
                break
        except:
            time.sleep(int(context.TimeIntervalInMilliSeconds))
            context.driver.refresh()
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception("Element is not found")
    
def pagedefaultpagedisplayed(context,var_varpage):
    i = 0
    page = str(common.get_data(context,var_varpage))
    title = context.driver.title
    if "NA" in page or "Add Remove" in page:
        return True
    else:
        all_window_handles = context.driver.window_handles
        while i < int(context.MaximumTimeInSecondsToWaitForControl):
            try:
                if len(all_window_handles) > 1:
                    for handle in all_window_handles:
                        context.driver.switch_to_window(handle)
                        page_title = context.driver.title
                        if page in page_title:
                            return True
                        return False
                else:
                    if page in title:
                        return True
                    return False
            except:
                time.sleep(int(context.TimeIntervalInMilliSeconds))
            i += 1
            if i >= int(context.MaximumTimeInSecondsToWaitForControl):
                raise Exception(" Unable to find the element ")
    
def labelmessagedisplayed(context,var_message):
    i = 0   
    valuetobeenter = str(common.get_data(context,var_message)) 
    if "NA" in valuetobeenter:
        return True
    while i < int(int(context.MaximumTimeInSecondsToWaitForControl)):
        try:
            xpath = "//*[contains(text(), '" + valuetobeenter + "')]"
            elements = common.webElements(context, "XPATH", xpath)
            for element in elements:
                if element.is_displayed():
                    return True
        except:
            time.sleep(int(context.WaitTimeIntervalInSeconds))
        i += 1
        if i >= int(context.MaximumTimeInSecondsToWaitForControl):
            raise Exception(" Unable to find the element ")
    