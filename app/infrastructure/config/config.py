from sqlalchemy.orm import DeclarativeBase,mapped_column,Mapped
from sqlalchemy import Integer,Uuid,text
import uuid
class Base(DeclarativeBase): # This class provides common behavior
    pass

class AutoIncInt: #This class provides the common behavior for ints Ids
    Id: Mapped[int] = mapped_column(Integer,primary_key=True,autoincrement=True)

class AutoIncUuid: #This class provides the common behavior for uuids Ids
    Id: Mapped[uuid.UUID] = mapped_column(Uuid(as_uuid=True),primary_key=True,server_default=text("NEWID()"))