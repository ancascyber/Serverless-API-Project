import azure.functions as func
import json
import logging

app = func.FunctionApp(http_auth_level=func.AuthLevel.ANONYMOUS)

@app.route(route='inventory')
def inventory(req: func.HttpRequest) -> func.HttpResponse:
    logging.info('Inventory endpoint called')
    data = {
        'items': [
            {'id': 1, 'name': 'Widget A', 'qty': 142, 'price': 9.99},
            {'id': 2, 'name': 'Widget B', 'qty': 58,  'price': 24.99},
            {'id': 3, 'name': 'Gadget X', 'qty': 300, 'price': 4.49},
        ],
        'warehouse': 'US-EAST-1',
        'last_updated': '2026-04-08T00:00:00Z'
    }
    return func.HttpResponse(
        json.dumps(data), mimetype='application/json', status_code=200
    )