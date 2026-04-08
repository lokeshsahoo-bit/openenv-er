from pydantic import BaseModel

class State(BaseModel):
    waiting_patients: int
    critical_patients: int
    available_doctors: int
    available_beds: int
    time_step: int

class Action(BaseModel):
    treat_patients: int
    assign_doctors: int
    allocate_beds: int