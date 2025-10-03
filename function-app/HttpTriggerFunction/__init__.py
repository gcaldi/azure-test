import azure.functions as func
import json
import logging

def main(req: func.HttpRequest) -> func.HttpResponse:
    """
    Azure Function HTTP Trigger
    This function responds to HTTP requests and can be used as an API endpoint.
    """
    logging.info('Python HTTP trigger function processed a request.')

    # Try to get the name parameter from query string or request body
    name = req.params.get('name')
    
    if not name:
        try:
            req_body = req.get_json()
        except ValueError:
            req_body = None
        
        if req_body:
            name = req_body.get('name')

    # Prepare response
    if name:
        response_data = {
            "message": f"Hello, {name}! This Azure Function is working.",
            "timestamp": func.datetime.datetime.now().isoformat(),
            "method": req.method,
            "url": req.url
        }
        return func.HttpResponse(
            json.dumps(response_data, indent=2),
            status_code=200,
            headers={"Content-Type": "application/json"}
        )
    else:
        response_data = {
            "message": "Hello! This Azure Function is working. Pass a 'name' parameter to get a personalized greeting.",
            "timestamp": func.datetime.datetime.now().isoformat(),
            "method": req.method,
            "url": req.url,
            "example": "Try: ?name=YourName or POST with JSON body {'name': 'YourName'}"
        }
        return func.HttpResponse(
            json.dumps(response_data, indent=2),
            status_code=200,
            headers={"Content-Type": "application/json"}
        )
