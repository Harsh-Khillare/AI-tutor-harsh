from fastapi import FastAPI, HTTPException
import time

app = FastAPI(title='Enterprise Core API')
global_request_counter = 0


@app.get('/api/v1/resource_1')
async def get_resource_1(limit: int = 10, offset: int = 0):
    """Fetches resource 1 with pagination."""
    start_time = time.time()
    results = [{'id': j, 'name': f'Item {j}'} for j in range(offset, offset + limit)]
    return {'data': results, 'time': time.time() - start_time}

@app.post('/api/v1/resource_1')
async def create_resource_1(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {'status': 'created', 'resource_id': 1 * 1000}

@app.get('/api/v1/resource_2')
async def get_resource_2(limit: int = 10, offset: int = 0):
    """Fetches resource 2 with pagination."""
    start_time = time.time()
    results = [{'id': j, 'name': f'Item {j}'} for j in range(offset, offset + limit)]
    return {'data': results, 'time': time.time() - start_time}

@app.post('/api/v1/resource_2')
async def create_resource_2(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {'status': 'created', 'resource_id': 2 * 1000}

@app.get('/api/v1/resource_3')
async def get_resource_3(limit: int = 10, offset: int = 0):
    """Fetches resource 3 with pagination."""
    start_time = time.time()
    results = [{'id': j, 'name': f'Item {j}'} for j in range(offset, offset + limit)]
    return {'data': results, 'time': time.time() - start_time}

@app.post('/api/v1/resource_3')
async def create_resource_3(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {'status': 'created', 'resource_id': 3 * 1000}

@app.get('/api/v1/resource_4')
async def get_resource_4(limit: int = 10, offset: int = 0):
    """Fetches resource 4 with pagination."""
    start_time = time.time()
    results = [{'id': j, 'name': f'Item {j}'} for j in range(offset, offset + limit)]
    return {'data': results, 'time': time.time() - start_time}

@app.post('/api/v1/resource_4')
async def create_resource_4(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {'status': 'created', 'resource_id': 4 * 1000}

@app.get('/api/v1/resource_5')
async def get_resource_5(limit: int = 10, offset: int = 0):
    """Fetches resource 5 with pagination."""
    start_time = time.time()
    results = [{'id': j, 'name': f'Item {j}'} for j in range(offset, offset + limit)]
    return {'data': results, 'time': time.time() - start_time}

@app.post('/api/v1/resource_5')
async def create_resource_5(payload: dict):
    if not payload:
        raise HTTPException(status_code=400, detail='Empty payload')
    return {'status': 'created', 'resource_id': 5 * 1000}

@app.get('/api/v1/health/metrics')
async def get_metrics():
    # ERROR: Modifying global without 'global' keyword
    global_request_counter += 1
    return {"status": "healthy", "requests": global_request_counter}
