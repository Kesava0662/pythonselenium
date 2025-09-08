# pylint: disable=missing-function-docstring
# pylint: disable=missing-module-docstring
# pylint: disable=undefined-variable
# pylint: disable=wildcard-import
# pylint: disable=unused-import

import os
import sys
from behave import *
import assertion
import newfeatureworkflow

currentDir = os.getcwd()
previousDir = os.path.dirname(currentDir) + '/' + 'shared' + '/' + 'steps'
sys.path.append(previousDir)


def parse_string(text):
    return text.strip()


register_type(Name=parse_string)
use_step_matcher("cfparse")


        

@when("I clicked Add Element in add remove")
def step(context):
     newfeatureworkflow.buttonaddelementclicked(context)
    

@when("I selected Add Element in add remove")
def step(context):
     newfeatureworkflow.buttonaddelementselected(context)
    