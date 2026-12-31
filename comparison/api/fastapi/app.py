from fastapi import Depends, FastAPI, HTTPException
from sqlmodel import Field, Session, SQLModel, create_engine, select


class TodoIn(SQLModel):
    model_config = {"extra": "forbid", "strict": True}
    text: str
    done: bool = False


class TodoPatch(TodoIn):
    text: str = None


class Todo(SQLModel, table=True):
    id: int | None = Field(default=None, primary_key=True)
    text: str
    done: bool = False


engine = create_engine("sqlite:///todo.db")
SQLModel.metadata.create_all(engine)
app = FastAPI()


def session():
    with Session(engine) as s:
        yield s


def find(id: int, s: Session = Depends(session)):
    todo = s.get(Todo, id)
    if not todo:
        raise HTTPException(404)
    return todo


def save(s, todo):
    s.add(todo)
    s.commit()
    s.refresh(todo)
    return todo


@app.get("/todo")
def index(s: Session = Depends(session)):
    return s.exec(select(Todo)).all()


@app.get("/todo/{id}")
def show(todo: Todo = Depends(find)):
    return todo


@app.post("/todo", status_code=201)
def create(body: TodoIn, s: Session = Depends(session)):
    return save(s, Todo(**body.model_dump()))


@app.patch("/todo/{id}")
def update(body: TodoPatch, todo: Todo = Depends(find), s: Session = Depends(session)):
    return save(s, todo.sqlmodel_update(body.model_dump(exclude_unset=True)))


@app.delete("/todo/{id}")
def delete(todo: Todo = Depends(find), s: Session = Depends(session)):
    s.delete(todo)
    s.commit()
# BEGIN finish


@app.post("/todo/{id}/finish")
def finish(todo: Todo = Depends(find), s: Session = Depends(session)):
    todo.done = True
    return save(s, todo)
# END finish
