from sqlalchemy import Integer,String,Boolean,DateTime,CheckConstraint,ForeignKey
from sqlalchemy.orm import Mapped,mapped_column,DeclarativeBase,relationship
from datetime import datetime

class Base(DeclarativeBase):
    pass


class Student(Base):
    __tablename__ = 'students'

    id : Mapped[int] = mapped_column(Integer,primary_key = True)
    name : Mapped[str] = mapped_column(String(50),nullable=False)
    age : Mapped[int] = mapped_column(Integer,nullable=False)
    email : Mapped[str] = mapped_column(String(100),unique = True,nullable=False)
    department: Mapped[str] = mapped_column(String(50),nullable = False)

    __table_args__ = (
        CheckConstraint("age >= 1 AND age <= 100", name="check_student_age"),
    )


class User(Base):
    __tablename__ = "users"

    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    email : Mapped[str] = mapped_column(String(100), unique=True, nullable=False)
    hased_password : Mapped[str] = mapped_column(String(255), nullable=False)
    role: Mapped[str] = mapped_column(
        String(50),
        default='student',
        server_default='student',
        nullable=False
        )
    refresh_tokens : Mapped[list["RefreshToken"]] = relationship(back_populates="user",cascade="all, delete-orphan")
    
    __table_args__ = (
        CheckConstraint(
            "role IN ('admin', 'student')",
            name="check_user_role"
        ),
    )


class RefreshToken(Base):
    __tablename__ = "refresh_tokens"

    id : Mapped[int] = mapped_column(Integer, primary_key=True)
    user_id : Mapped[int] = mapped_column(ForeignKey("users.id"),nullable = False, index= True)
    token_hash : Mapped[str] = mapped_column(String(255),unique=True,nullable=False)
    expires_at: Mapped[datetime] = mapped_column(DateTime(timezone=True), nullable=False)
    revoked : Mapped[bool] =  mapped_column(Boolean,default=False,nullable=False)
    user : Mapped["User"] = relationship(back_populates="refresh_tokens")