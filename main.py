from fastapi import FastAPI 
from pydantic import BaseModel, EmailStr, ConfigDict
app = FastAPI() 

class Item(BaseModel):
    name: str 
    description: str | None = None 
    price: float 
    tax: float | None = None 
    email: EmailStr     # 必填，自动校验邮箱格式
    password: str

    model_config = ConfigDict(
        json_schema_extra={  # 在 API 文档中显示示例
            "examples": [
                {
                    "name": "Foo",
                    "price": 35.4
                }
            ]
        }
    )
    

@app.get("/")
async def root(): 
    return {"message":"hello world"}


@app.post("/items")
async def create_item(item:Item):
    print(item)
    print(item.name)
    item_dict = item.model_dump()
    print(item_dict)
    item_json = item.model_dump_json()
    print(item_json)
    # return {"item": item.model_dump(exclude={"password"})} # 排除密码字段
    return {"item": item}