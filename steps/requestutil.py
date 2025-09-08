# pylint: disable=missing-module-docstring
# pylint: disable=undefined-variable
# pylint: disable=broad-exception-raised
# pylint: disable=too-many-locals
# pylint: disable=line-too-long
# pylint: disable=missing-timeout
# pylint: disable=too-many-branches
# pylint: disable=unused-variable
import base64
import json

import requests


def set_api_endpoint(context, text):
    """This method sets the API endpoint URL in the context
    and logs the URL in each step message."""
    context.api_url = text
    context.eachStepMessage.append(context.api_url)


def set_apimethod(context, text):
    """This method sets the API request method type in the context."""
    context.method_type = text
    context.eachStepMessage.append(context.method_type)


def set_api_parameter(context, text):
    """This method sets the API parameter in the context."""
    context.APIparameter = text
    context.eachStepMessage.append(context.APIparameter)


def set_api_basicauth(context, text):
    """This method sets the API Basicauth in the context."""
    context.APIbasicauth = text
    context.eachStepMessage.append(context.APIbasicauth)


def set_requestpayload(context, text):
    """This method sets the API request payload in the context."""
    context.request_payload = text
    context.eachStepMessage.append(context.request_payload)


def set_api_headers(context, header):
    """This method sets the API request headers in the context."""
    my_dict = {}
    input_parameters = str(header).split(',')
    for parameter in input_parameters:
        header_text = parameter.split(':')
        if len(header_text) > 1:
            header_value = str(header_text[1])
            if '@colon' in str(header_value):
                header_value = header_value.replace('@colon', ':')
            my_dict[header_text[0]] = header_value
    context.api_header = my_dict
    context.eachStepMessage.append(str(context.api_header))


def set_api_response_dictionary(context, text, key):
    """This method extracts values from the API response and
    stores them in a dictionary using a specified key."""
    split_text = text.split(",")
    data = json.loads(context.api_response)
    if not hasattr(context.config, 'userdata_dict_api_response'):
        context.config.userdata_dict_api_response = {}
    local_dict_api_response = {}

    for i in range(len(split_text)):
        value = ""
        if '.' in split_text[i]:
            splitdot = split_text[i].split(".")
            if len(splitdot) == 2:
                value = data[splitdot[0]][splitdot[1]]
            elif len(splitdot) == 3:
                value = data[splitdot[0]][splitdot[1]][splitdot[2]]
            elif len(splitdot) == 4:
                value = data[splitdot[0]][splitdot[1]][splitdot[2]][splitdot[3]]
        else:
            value = data.get(split_text[i], None)
        dict_key = key + "." + split_text[i]
        local_dict_api_response[dict_key] = value
        context.eachStepMessage.append("key: " + str(dict_key) + ",value: " + str(value))
    context.dict_api_response = local_dict_api_response
    context.config.userdata_dict_api_response.update(local_dict_api_response)


def get_api_response_value(context, text):
    """This method replaces placeholders in a text with corresponding values from the API response dictionary."""
    try:
        combined_dict = {}
        if hasattr(context.config, 'userdata_dict_api_response'):
            combined_dict.update(context.config.userdata_dict_api_response)
        combined_dict.update(context.dict_api_response)

        for key, value in combined_dict.items():
            if f"@{key}" in text:
                try:
                    int(value)
                    if f'"@{key}"' in text:
                        text = text.replace(f'"@{key}"', value)
                    else:
                        text = text.replace(f"@{key}", value)
                except ValueError:
                    text = text.replace(f"@{key}", value)
        return text
    except Exception:
        return text


def execute_api_and_verify_response(context, execute_api_and_verify_response):
    """This method executes an API request and verifies the response based on the method type and expected status codes."""
    verified = False
    content = ""
    apiurl, methodtype, requestparameter, apiheaders = None, None, None, None
    oauth2, basicauth = None, None
    if context.api_url is not None:
        apiurl = context.api_url
    if context.method_type is not None:
        methodtype = context.method_type
    try:
        if context.request_payload is not None:
            requestparameter = context.request_payload
    except AttributeError:
        print()
    if context.api_header is not None:
        apiheaders = context.api_header
    response = requests.request('GET', apiurl, headers=apiheaders)
    if apiheaders is not None and 'IMAGE / PNG' in apiheaders and methodtype.upper() == 'GET':
        try:
            # response = requests.request('GET', apiurl, headers=apiheaders)
            res_code = response.status_code
            if res_code in (200, 201, 202):
                verified = True
                print('Refer to the attached image to check output.')
            image = response.content
            base64_string = base64.b64encode(image).decode('utf-8')
        except Exception as e:
            print('Error------------', e)
            verified = False
        return verified
    else:
        requests.packages.urllib3.disable_warnings()
        headers = {}
        if basicauth is not None:
            basic_auth_split = basicauth.split(',')
            auth = (basic_auth_split[0], basic_auth_split[1])
            headers['Authorization'] = 'Basic ' + (basic_auth_split[0] + ':' + basic_auth_split[1]).encode(
                'base64').rstrip()
        if str(methodtype.lower()) == 'post':
            response = requests.post(apiurl, data=requestparameter, headers=apiheaders)
        elif str(methodtype.lower()) == 'get':
            response = requests.get(apiurl, headers=apiheaders)
        elif str(methodtype.lower()) == 'put':
            response = requests.put(apiurl, data=requestparameter, headers=apiheaders)
        elif str(methodtype.lower()) == 'delete':
            response = requests.delete(apiurl, headers=apiheaders)
        elif str(methodtype.lower()) == 'patch':
            response = requests.patch(apiurl, data=requestparameter, headers=apiheaders)
        numeric_status_code = response.status_code
        content = "Status code: " + str(numeric_status_code) + "  Response: " + response.text
        allheaders = str(response.headers)
        context.api_all_headers = allheaders
        context.api_response = response.text
        context.eachStepMessage.append(context.api_response)
        if execute_api_and_verify_response.upper() == 'VERIFY_NEGATIVE'.upper() and numeric_status_code in [400, 500,
                                                                                                            401, 415,
                                                                                                            000]:
            context.eachStepMessage.append(str(numeric_status_code))
            verified = True
        elif numeric_status_code in [201, 200, 202, 204]:
            context.eachStepMessage.append(str(numeric_status_code))
            verified = True
        else:
            print('Unsuccessful response. Status code:', numeric_status_code)
            verified = False
        if isinstance(execute_api_and_verify_response, str):
            split_array = execute_api_and_verify_response.split(",")
            for item in split_array:
                if item in content:
                    verified = True
                    context.eachStepMessage.append(f"{item} is verified in API output.")
                else:
                    verified = False
                    context.eachStepMessage.append(f"{item} is not verified in API output.")
                    break
        return verified


def verify_response_header(context, param):
    try:
        header_list = context.api_header
        param = param.split(':')
        for item in param:
            if item in header_list or item in header_list.values():
                context.eachStepMessage.append("Verified response header : "+str(item))
                return True
    except requests.RequestException as e:
        print(f"Request failed: {e}")
        return False


def verify_api_response(context, param):
    apiurl, methodtype, requestparameter, apiheaders = None, None, None, None
    if context.api_url is not None:
        apiurl = context.api_url
    if context.method_type is not None:
        methodtype = context.method_type
    if context.api_header is not None:
        apiheaders = context.api_header
    try:
        response = requests.request(methodtype, apiurl, headers=apiheaders)
        res_code = response.status_code
        if param == res_code:
            return True
        elif res_code in (200, 201, 202):
            return True
        else:
            return False
    except Exception as e:
        print(e)
        return False