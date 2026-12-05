from app.repositories.workout_plan_exercise import WorkoutPlanExerciseRepository
from app.schemas.workout_plan_exercise import CreateWorkoutPlanExercise, UpdateWorkoutPlanExercise
from app.database.models.workout_plan_exercise import WorkoutPlanExercise
from app.services.workout_plan import WorkoutPlanService
# from app.services.exercise import ExerciseNotFoundError
from app.repositories.exercise import ExerciseRepository

class ExerciseNotFoundError(Exception):
    pass

class WorkoutPlanExerciseNotFoundError(Exception):
    pass

class InvalidWorkoutPlanExerciseUpdateError(Exception):
    pass

class WorkoutPlanExerciseService:
    def __init__(self, repository: WorkoutPlanExerciseRepository, exercise_repository: ExerciseRepository, workout_plan_service: WorkoutPlanService) -> None:
        self.repository = repository
        self.exercise_repository = exercise_repository
        self.workout_plan_service = workout_plan_service

    async def create(self, plan_id: int, user_id: int,  data: CreateWorkoutPlanExercise) -> WorkoutPlanExercise:
        await self.workout_plan_service.get_by_id(plan_id=plan_id, user_id=user_id)

        exercise = await self.exercise_repository.get_by_id(exercise_id=data.exercise_id)
        if exercise is None:
            raise ExerciseNotFoundError()
        
        return await self.repository.create(plan_id=plan_id, data=data)

    async def get_by_plan_id(self, plan_id: int, user_id: int) -> list[WorkoutPlanExercise]:
        await self.workout_plan_service.get_by_id(plan_id=plan_id, user_id=user_id)
        return await self.repository.get_plan_by_id(plan_id=plan_id)

    async def delete(self, plan_id: int, plan_exercise_id: int, user_id: int) -> None:
        await self.workout_plan_service.get_by_id(plan_id=plan_id, user_id=user_id)
        plan_exercise = await self.repository.get_by_id(plan_id=plan_id, plan_exercise_id=plan_exercise_id)
        if plan_exercise is None:
            raise WorkoutPlanExerciseNotFoundError()
        await self.repository.delete(plan_exercise=plan_exercise)

    async def update(self, plan_id: int, plan_exercise_id: int, user_id: int, data: UpdateWorkoutPlanExercise)  -> WorkoutPlanExercise:
        await self.workout_plan_service.get_by_id(plan_id=plan_id, user_id=user_id)
        plan_exercise = await self.repository.get_by_id(plan_id=plan_id, plan_exercise_id=plan_exercise_id)
        if plan_exercise is None:
            raise WorkoutPlanExerciseNotFoundError()
        
        changes = data.model_dump(exclude_unset=True)
      
        if any(value is None for value in changes.values()):
            raise InvalidWorkoutPlanExerciseUpdateError()
        
        return await self.repository.update(plan_exercise=plan_exercise, changes=changes)