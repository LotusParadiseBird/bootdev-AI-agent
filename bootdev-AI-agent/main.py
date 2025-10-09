import os, sys
from dotenv import load_dotenv
from google import genai
from google.genai import types
from config import *
from functions.get_files_info import schema_get_files_info
from call_function import available_functions, call_function

def main():
    load_dotenv()
    api_key = os.environ.get("GEMINI_API_KEY")
    client = genai.Client(api_key=api_key)
    
    args = sys.argv[1:]

    if not args:
        print("ERROR - Usage: python3 main.py <prompt>")
        sys.exit(1)
    
    options_included = False
    index_counter = 0

    while not options_included and index_counter < len(args):
        #print(args[index_counter][:2])
        if args[index_counter][:2] == "--":
            options_included = True
            break
        index_counter += 1


    prompt = " ".join(args[:index_counter])
    options = args[index_counter:]

    if "--verbose" in options:
        verbose = True
    else:
        verbose = False

    #print(prompt)
    #print(options)
    
    messages = [types.Content(role="user", parts=[types.Part(text=prompt)]),]

    try:
        iterations = 1
        while iterations <= 20:
            #print(f"iteration {iterations} starting")
            messages = generate_content(client, messages, verbose)
            #print(f"iteration {iterations} completed")
            if isinstance(messages, str):
                print("OPERATION COMPLETED!")
                print(messages)
                break
            iterations += 1
            if iterations > 20:
                print("maximum iterations hit")

    except Exception as e:
        return f"Error generating content: {e}"




def generate_content(client, messages, verbose):
    response = client.models.generate_content(model = model_name, contents = messages, config=types.GenerateContentConfig(system_instruction=system_prompt, tools=[available_functions]))
    for candidate in response.candidates: #adds the response to the messages list
        messages.append(candidate.content)
    
    if verbose:
        #print(f"User prompt: {prompt}")
        print(f"Prompt tokens: {response.usage_metadata.prompt_token_count}")
        print(f"Response tokens: {response.usage_metadata.candidates_token_count}")
 
    if not response.function_calls:
        return response.text

    print(response.function_calls)
    function_responses = []
    for f in response.function_calls:
        function_call_result = call_function(f, verbose)
        
        if not function_call_result.parts[0].function_response.response:
            raise Exception(f"No response recieved from {f}")

        if verbose:
            print(f"-> {function_call_result.parts[0].function_response.response}")

        function_responses.append(function_call_result.parts[0])

    #types.Content(role="user", parts=function_responses)

    #types.FunctionResponse(name=function_call_result.parts[0].function_response.name, response=function_call_part.parts[0].function_response.response)

    function_call_result_responses = types.FunctionResponse()
    #print("adding new user response to messages")
    messages.append(types.Content(role="user", parts=function_responses))
    #print("user response added to messages")

    if not function_responses:
        raise Exception("no function responses generated, exiting.")
        
        #print(f"Calling function: {f.name}({f.args})")
    
    return messages
    
    




main()
