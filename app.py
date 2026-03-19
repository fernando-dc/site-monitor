from fastapi import FastAPI

app = FastAPI()


@app.get('/')
async def root():
    return {'message': 'Root path'}


@app.get('/health')
async def health() -> dict[str, str]:
    return {'status': 'ok'}
