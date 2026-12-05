from pydantic import BaseModel, ValidationError 

class Product(BaseModel):
    product_id: int
    name: str = "Ram"

# Optional and non-nullable 
# what happens when value is not provided in dict 
value = {
    "product_id" : "50"
}

try:
    p1 = Product(**value)
    print(p1)
except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")


print("second one -------------------------")

value = {
    "product_id" : "50",
    "name": None
}

try:
    p1 = Product(**value)
    print(p1)
except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")


print("third one -------------------------")
from pydantic import BaseModel, ValidationError 

class Product(BaseModel):
    product_id: int
    name: str | None = None

# Optional and nullable 
# what happens if value is None
value = {
    "product_id" : "50",
    
}

try:
    p1 = Product(**value)
    print(p1)
except ValidationError as e:
    print(f"Total number of error: {e.error_count()}")
    for err in e.errors():
        print(f"Fields : {err['loc']}  , Type : {err['type']} ,  Message: {err['msg']}")

print("fifth one -------------------------")

class Product(BaseModel):
    product_id: int = "abc"

p = Product()
print(p)



# Question for students 

# Create an ExperimentRun(BaseModel) for an ML training tracker with:
# experiment_name: str (required, non-nullable)
# parent_run_id: str | None (required key, can be None)
# learning_rate: float = 0.001 (optional, non-nullable)
# run_id: UUID (auto-generated fresh UUID per instance via default_factory)
# metrics: dict[str, float] (defaults to a fresh empty dict {} via default_factory)
# Test creating 2 separate runs and verify run1.run_id != run2.run_id!

from pydantic import BaseModel, Field
from uuid import UUID, uuid4

class ExperimentRun(BaseModel):

    experiment_name: str

    parent_run_id: str | None

    learning_rate: float = 0.001

    run_id: UUID = Field(default_factory=uuid4)

    metrics: dict[str, float] = Field(default_factory=dict)

run1 = ExperimentRun(
    experiment_name="Linear Regression",
    parent_run_id=None
)

run2 = ExperimentRun(
    experiment_name="Logistic Regression",
    learning_rate = 0.02,
    parent_run_id="RUN1"
)

print(run1)
print(run2)

print(run1.run_id != run2.run_id)

from typing import Literal
from pydantic import validate_call
@validate_call
def set_status(status: Literal["success", "failed", "pending"]):
    print(status)

set_status("success")  # Valid
set_status("failed")   # Valid
#set_status("hello")    # Type checker error this is only in pydantic class

import numpy as np

arr = np.array([10,20,30])
print(arr)

from pydantic import BaseModel,Field 
from uuid import UUID, uuid4
from datetime import datetime,UTC

class LLMChatRequest(BaseModel):
    # Required
    prompt: str

    # Optional with sensible production defaults
    model: str = "gpt-4o-mini"
    temperature: float = 0.7
    max_tokens: int | None = None          # None = let provider use model default
    system_prompt: str | None = None       # Optional system instruction
    stop_sequences: list[int] = Field(default_factory=list[int])

    # Auto-generated metadata per request
    trace_id: UUID = Field(default_factory=uuid4)
    created_at: datetime = Field(default_factory=lambda: datetime.now(UTC))
req = LLMChatRequest(prompt="Explain RAG in 2 sentences.")
#req = LLMChatRequest(prompt="Explain RAG in 2 sentences.", stop_sequences=[1,'hi',3])
print(req)

req.stop_sequences.append('hi')
#req.stop_sequences=['hi']

print(req)
#--------------------------------------------------------------------------------------------------------

from typing import Annotated
from pydantic import BaseModel, Field, ValidationError, PositiveInt

ProbVal = Annotated[float, Field(gt=0.0,lt=1.0,allow_inf_nan=False)]

class NewClass(BaseModel):
     request_id: PositiveInt
     class_prob: list[ProbVal] = Field(min_length=2, max_length=10)
     embadding: list[ProbVal] = Field(min_length=3,max_length=6, repr=False)


p = NewClass(request_id=101,class_prob=[0.1,0.2], embadding=[0.3,0.6,0.4])
#p.class_prob.append("kaa")
print(p.class_prob)
#-----------------------------------------------------------------------------------------