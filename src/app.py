
from fastapi import FastAPI
app=FastAPI()

projects=[]

@app.post('/projects')
def create_project(p: dict):
    projects.append(p)
    return p

@app.get('/projects')
def get_projects():
    return projects
