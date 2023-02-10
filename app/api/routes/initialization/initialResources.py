from fastapi import APIRouter
from tools.runQuery import runUpdateQuery, runSelectQuery
from tools.createQuery import readQuery, getValue, createQueryFromFile
from decouple import config

baseDIR = config("APIDIR")
queryDIR = baseDIR+"/routes/initialization/queries/"

ontoName = config("BASEURI")
router = APIRouter(
    prefix="/initialization/resources",
    tags=["Initialization"])

@router.get("/status/")
def initializeStatus():
    return runUpdateQuery(readQuery("initializeStatus", queryDIR))

@router.get("/buffer/")
def getBuffer():
    pass

@router.get("/machine/")
def getMachine():
    pass

@router.get("/robot/")
def getRobot():
    pass