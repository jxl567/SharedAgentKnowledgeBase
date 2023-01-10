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

getGeneralName = lambda element: getValue(element, "general")

def implementCoordinates(coordinates, generalDict={}):
    for element in coordinates["results"]["bindings"]:

        generalName = getGeneralName(element)

        if generalName not in generalDict.keys():
            generalDict[generalName] = {
                "x": float(element["xCoordinate"]["value"]),
                "y": float(element["yCoordinate"]["value"])
            }

    return generalDict

def implementProcessNames(processNames, generalDict):
    print(processNames)
    processNamesList = []
    for element in processNames["results"]["bindings"]:
        generalName = getGeneralName(element)
        processNamesList.append(generalName)
        #processNamesList.append(element)
    generalDict["processNames"] = processNamesList
    return generalDict

@router.get("/")
def getGeneral():
    coordinates = runSelectQuery(readQuery("getGeneralCoordinates", queryDIR))
    processNames = runSelectQuery(readQuery("getGeneralProcessNames", queryDIR))

    generalDict = implementCoordinates(coordinates)
    generalDict = implementProcessNames(processNames, generalDict)

    return generalDict