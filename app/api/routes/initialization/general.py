from fastapi import APIRouter
from tools.runQuery import runUpdateQuery, runSelectQuery
from tools.createQuery import readQuery, getValue
from decouple import config

baseDIR = config("APIDIR")
queryDIR = baseDIR+"/routes/initialization/queries/"

ontoName = config("BASEURI")
router = APIRouter(
    prefix="/initialization/general",
    tags=["Initialization"])

def implementCoordinates(coordinates, generalDict={}):
    return generalDict

def implementProcessNames(processNames, generalDict):
    return generalDict

@router.get("/")
def getGeneral():
    coordinates = runSelectQuery(readQuery("getGeneralCoordinates", queryDIR))
    processNames = runSelectQuery(readQuery("getGeneralProcessNames", queryDIR))

    generalDict = implementCoordinates(coordinates)
    generalDict = implementProcessNames(coordinates, generalDict)

    '''
    generalDict = {}

    generalDict["simulationSize"] = {}
    generalDict["simulationSize"]["x"] = 160
    generalDict["simulationSize"]["y"] = 120

    generalDict["exitHumanLocation"] = {}
    generalDict["exitHumanLocation"]["x"] = 10
    generalDict["exitHumanLocation"]["y"] = 10

    generalDict["exitPartLocation"] = {}
    generalDict["exitPartLocation"]["x"] = 6
    generalDict["exitPartLocation"]["y"] = 10

    generalDict["storageBufferLocation"] = {}
    generalDict["storageBufferLocation"]["x"] = 142
    generalDict["storageBufferLocation"]["y"] = 60

    generalDict["processNames"] = ["S1",
                                   "S2",
                                   "S3",
                                   "S4",
                                   "S5",
                                   "S6",]

    '''
    return processNames