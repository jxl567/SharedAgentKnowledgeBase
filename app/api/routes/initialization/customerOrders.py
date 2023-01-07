from fastapi import APIRouter
from tools.runQuery import runUpdateQuery, runSelectQuery
from tools.createQuery import readQuery, getValue
from decouple import config

baseDIR = config("APIDIR")
queryDIR = baseDIR+"/routes/initialization/queries/"

ontoName = config("BASEURI")
router = APIRouter(
    prefix="/initialization/customerOrders",
    tags=["Initialization"])

@router.get("/")
def getCustomerOrders():
    pass