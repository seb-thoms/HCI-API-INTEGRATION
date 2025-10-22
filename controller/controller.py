from model.model import get_completion
from view.view import display_response

def run_app():
    # Controller handles input
    prompt = input("Enter your prompt: ")
    
    # Call model
    response = get_completion(prompt)
    
    # Send output to view
    display_response(response)
