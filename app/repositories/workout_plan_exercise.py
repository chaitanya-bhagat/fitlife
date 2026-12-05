from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.workout_plan_exercise import WorkoutPlanExercise
from app.schemas.workout_plan_exercise import CreateWorkoutPlanExercise
from sqlalchemy import select

class WorkoutPlanExerciseRepository:
    def __init__(self, session: AsyncSession) -> None:
        self.session = session

    async def create(self, plan_id:int, data: CreateWorkoutPlanExercise) -> WorkoutPlanExercise:
        plan_exercise = WorkoutPlanExercise(
            workout_plan_id=plan_id,
            exercise_id=data.exercise_id,
            sets=data.sets,
            reps=data.reps,
            position=data.position,
        )
        self.session.add(plan_exercise)
        await self.session.commit()
        await self.session.refresh(plan_exercise)
        return plan_exercise

    async def get_plan_by_id(self, plan_id:int) -> list[WorkoutPlanExercise]:
        statement = (
            select(WorkoutPlanExercise).where(WorkoutPlanExercise.workout_plan_id == plan_id).order_by(WorkoutPlanExercise.position.asc(), WorkoutPlanExercise.id.asc())
        )
        result = await self.session.execute(statement)
        return list(result.scalars().all())
    
    async def get_by_id(self, plan_id: int, plan_exercise_id: int) -> WorkoutPlanExercise | None:
        statement = (
            select(WorkoutPlanExercise).
            where(WorkoutPlanExercise.id == plan_exercise_id, WorkoutPlanExercise.workout_plan_id == plan_id)
        )
        result = await self.session.execute(statement)
        return result.scalar_one_or_none()

    async def delete(self, plan_exercise: WorkoutPlanExercise) -> None:
        await self.session.delete(plan_exercise)
        await self.session.commit()

    async def update(self, plan_exercise: WorkoutPlanExercise, changes: dict) -> WorkoutPlanExercise:
        for key, value in changes.items():
            setattr(plan_exercise, key, value)
        # self.session.add(plan_exercise)
        await self.session.commit()
        await self.session.refresh(plan_exercise)
        return plan_exercise
