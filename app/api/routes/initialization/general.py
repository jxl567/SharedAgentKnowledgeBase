from fastapi import APIRouter
from tools.runQuery import runUpdateQuery, runSelectQuery
from tools.createQuery import readQuery, getValue
from decouple import config
#01/10/2023
baseDIR = config("APIDIR")
queryDIR = baseDIR+"/routes/initialization/queries/"

ontoName = config("BASEURI")
router = APIRouter(
    prefix="/initialization/general",
    tags=["Initialization"])

getLocatonName = lambda element: getValue(element, "locType")
getProcessName = lambda element: getValue(element, "processName")

def implementCoordinates(coordinates, generalDict={}):
    for element in coordinates["results"]["bindings"]:

        locationName = getLocatonName(element)

        if locationName not in generalDict.keys():
            generalDict[locationName] = {
                "x": float(element["xCoordinate"]["value"]),
                "y": float(element["yCoordinate"]["value"])
            }

    return generalDict

def implementProcessNames(processNames, generalDict):
    print(processNames)
    processNamesList = []
    for element in processNames["results"]["bindings"]:
        processName = getProcessName(element)
        processNamesList.append(processName)
        #processNamesList.append(element)
    generalDict["processNames"] = processNamesList
    return generalDict

@router.get("/")
def getGeneral():
    coordinates = runSelectQuery(readQuery("getGeneralCoordinates", queryDIR))
    print(coordinates)
    processNames = runSelectQuery(readQuery("getGeneralProcessNames", queryDIR))

    generalDict = implementCoordinates(coordinates)
    generalDict = implementProcessNames(processNames, generalDict)

    return generalDict