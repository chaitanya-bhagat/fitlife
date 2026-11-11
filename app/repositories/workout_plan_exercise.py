from sqlalchemy.ext.asyncio import AsyncSession
from app.database.models.workout_plan_exercise import WorkoutPlanExercise
from app.schemas.workout_plan_exercise import CreateWorkoutPlanExercise

class WorkoutPlanExerciseRepository:
    def __init(self, session: AsyncSession) -> None:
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