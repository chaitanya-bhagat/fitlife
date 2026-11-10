from sqlalchemy import ForeignKey, Integer
from sqlalchemy.orm import Mapped, mapped_column
from app.database.base import Base

class WorkoutPlanExercise(Base):
    __tablename__ = "table_workout_plan_exercise"

    id: Mapped[int] = mapped_column(primary_key=True)
    workout_plan_id: Mapped[int] = mapped_column(
        ForeignKey("table_workout_plan.id", ondelete="CASCADE"),
        nullable=False,
        index=True,
    )
    exercise_id: Mapped[int] = mapped_column(
        ForeignKey("table_exercise.id"),
        nullable=False,
    )
    sets: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    reps: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )
    position: Mapped[int] = mapped_column(
        Integer,
        nullable=False,
    )