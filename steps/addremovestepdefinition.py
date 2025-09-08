# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring
# pylint: disable=undefined-variable
# pylint: disable=wildcard-import
# pylint: disable=unused-import

import os
import sys
from behave import *
import assertion
import addremoveworkflow

currentDir = os.getcwd()
previousDir = os.path.dirname(currentDir) + '/' + 'shared' + '/' + 'steps'
sys.path.append(previousDir)


def parse_string(text):
    return text.strip()


register_type(Name=parse_string)
use_step_matcher("cfparse")


        

@when("I copied count Delete common_button in add remove")
def step(context):
     addremoveworkflow.buttondeletecommonbuttoncopiedcount(context)
    

@when("I click by index Delete common_button in add remove as '{var_2:Name?}'")
def step(context,var_2):
     addremoveworkflow.buttondeletecommonbuttonclickbyindex(context,var_2)
    

@when("I copied list Delete common_button in add remove")
def step(context):
     addremoveworkflow.buttondeletecommonbuttoncopiedlist(context)
    

@when("I click by last index Delete common_button in add remove")
def step(context):
     addremoveworkflow.buttondeletecommonbuttonclickbylastindex(context)
    

@when("I click random Delete common_button in add remove")
def step(context):
     addremoveworkflow.buttondeletecommonbuttonclickrandom(context)
    

@when("I click until not visible Delete common_button in add remove")
def step(context):
     addremoveworkflow.buttondeletecommonbuttonclickuntilnotvisible(context)
    

@when("I click random Delete common_img in add remove")
def step(context):
     addremoveworkflow.imagedeletecommonimgclickrandom(context)
    

@then("verify copied count Delete common_label in add remove")
def step(context):
    assertion.assert_true(context,addremoveworkflow.labeldeletecommonlabelverifycopiedcount(context))
    

@when("I copied count Delete common_label in add remove")
def step(context):
     addremoveworkflow.labeldeletecommonlabelcopiedcount(context)
    

@then("verify content in column Delete common_label in add remove as '{var_delete:Name?}'")
def step(context,var_delete):
    assertion.assert_true(context,addremoveworkflow.labeldeletecommonlabelverifycontentincolumn(context,var_delete))
    

@when("I click by last index Delete common_label in add remove")
def step(context):
     addremoveworkflow.labeldeletecommonlabelclickbylastindex(context)
    

@when("I copied list Delete common_label in add remove")
def step(context):
     addremoveworkflow.labeldeletecommonlabelcopiedlist(context)
    

@then("verify count Delete common_link in add remove as '{var_15:Name?}'")
def step(context,var_15):
    assertion.assert_true(context,addremoveworkflow.linkdeletecommonlinkverifycount(context,var_15))
    

@when("I copied count Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkcopiedcount(context)
    

@then("verify copied count Delete common_link in add remove")
def step(context):
    assertion.assert_true(context,addremoveworkflow.linkdeletecommonlinkverifycopiedcount(context))
    

@then("verify records displayed Delete common_link in add remove")
def step(context):
    assertion.assert_true(context,addremoveworkflow.linkdeletecommonlinkverifyrecordsdisplayed(context))
    

@then("verify content in column Delete common_link in add remove as '{var_delete:Name?}'")
def step(context,var_delete):
    assertion.assert_true(context,addremoveworkflow.linkdeletecommonlinkverifycontentincolumn(context,var_delete))
    

@when("I copied list Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkcopiedlist(context)
    

@when("I click by index Delete common_link in add remove as '{var_4:Name?}'")
def step(context,var_4):
     addremoveworkflow.linkdeletecommonlinkclickbyindex(context,var_4)
    

@when("I click by last index Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkclickbylastindex(context)
    

@when("I copy available records Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkcopyavailablerecords(context)
    

@when("I click random Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkclickrandom(context)
    

@when("I click until not visible Delete common_link in add remove")
def step(context):
     addremoveworkflow.linkdeletecommonlinkclickuntilnotvisible(context)
    

@then("verify count Delete common_TB in add remove as '{var_deleteCommon_tb1:Name?}'")
def step(context,var_deleteCommon_tb1):
    assertion.assert_true(context,addremoveworkflow.textboxdeletecommontbverifycount(context,var_deleteCommon_tb1))
    

@then("verify records less than given count Delete common_TB in add remove as '{var_deleteCommon_tb2:Name?}'")
def step(context,var_deleteCommon_tb2):
    assertion.assert_true(context,addremoveworkflow.textboxdeletecommontbverifyrecordslessthangivencount(context,var_deleteCommon_tb2))
    

@then("verify matching records Delete common_TB in add remove as '{var_deleteCommon_tb3:Name?}'")
def step(context,var_deleteCommon_tb3):
    assertion.assert_true(context,addremoveworkflow.textboxdeletecommontbverifymatchingrecords(context,var_deleteCommon_tb3))
    

@then("verify content in column Delete common_TB in add remove as '{var_deleteCommon_tb4:Name?}'")
def step(context,var_deleteCommon_tb4):
    assertion.assert_true(context,addremoveworkflow.textboxdeletecommontbverifycontentincolumn(context,var_deleteCommon_tb4))
    

@then("verify content not displayed in column Delete common_TB in add remove as '{var_deleteCommon_tb5:Name?}'")
def step(context,var_deleteCommon_tb5):
    assertion.assert_true(context,addremoveworkflow.textboxdeletecommontbverifycontentnotdisplayedincolumn(context,var_deleteCommon_tb5))
    

@when("I refresh until Refresh_U_button in add remove")
def step(context):
     addremoveworkflow.buttonrefreshubuttonrefreshuntil(context)
    

@when("I refresh until Refresh_U_img in add remove")
def step(context):
     addremoveworkflow.imagerefreshuimgrefreshuntil(context)
    

@when("I refresh until Refresh_U_label in add remove")
def step(context):
     addremoveworkflow.labelrefreshulabelrefreshuntil(context)
    

@when("I refresh until Refresh_U_link in add remove")
def step(context):
     addremoveworkflow.linkrefreshulinkrefreshuntil(context)
    

@when("I refresh until Refresh_U_page in add remove")
def step(context):
     addremoveworkflow.pagerefreshupagerefreshuntil(context)
    

@then("'{var_page:Name?}' is displayed with '{var_content:Name?}'")
def step(context,var_page,var_content):
    assertion.assert_true(context,addremoveworkflow.pagedefaultpagedisplayed(context,var_page))
    assertion.assert_true(context, addremoveworkflow.labelmessagedisplayed(context,var_content))
    if str(context.softAssertion).lower() == 'true':
        assertion.assert_all(context)