from fastapi import APIRouter, Depends, HTTPException, status
from sqlalchemy.ext.asyncio import AsyncSession

from app.api.dependencies.auth import get_db
from app.database.models.user import User
from app.api.dependencies.auth import get_current_user

from app.repositories.exercise import ExerciseRepository
from app.repositories.workout_plan import WorkoutPlanRepository
from app.repositories.workout_plan_exercise import WorkoutPlanExerciseRepository

from app.services.workout_plan import WorkoutPlanService, WorkoutPlanNotFoundError
from app.services.workout_plan_exercise import (
    WorkoutPlanExerciseService,
    ExerciseNotFoundError,
    WorkoutPlanExerciseNotFoundError,
    InvalidWorkoutPlanExerciseUpdateError,
)

from app.schemas.workout_plan_exercise import (
    CreateWorkoutPlanExercise,
    GetWorkoutPlanExercise,
    UpdateWorkoutPlanExercise,
)

router = APIRouter(
    prefix="/workout-plans",
    tags=["Workout Plan Exercises"],
)


def get_workout_plan_exercise_service(
    db: AsyncSession = Depends(get_db),
) -> WorkoutPlanExerciseService:
    workout_plan_repository = WorkoutPlanRepository(db)
    exercise_repository = ExerciseRepository(db)
    workout_plan_exercise_repository = WorkoutPlanExerciseRepository(db)
    workout_plan_service = WorkoutPlanService(workout_plan_repository)
    return WorkoutPlanExerciseService(
        repository=workout_plan_exercise_repository,
        exercise_repository=exercise_repository,
        workout_plan_service=workout_plan_service,
    )

@router.post("/{plan_id}/exercises", response_model=GetWorkoutPlanExercise, status_code=status.HTTP_201_CREATED)
async def create_workout_plan_exercise(
    plan_id: int,
    payload: CreateWorkoutPlanExercise,
    current_user: User = Depends(get_current_user),
    service: WorkoutPlanExerciseService = Depends(get_workout_plan_exercise_service),
):
    try:
        return await service.create(plan_id=plan_id, user_id=current_user.id, data=payload)
    except WorkoutPlanNotFoundError:   
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        ) from None
    except ExerciseNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Exercise not found",
        ) from None

@router.get("/{plan_id}/exercises", response_model=list[GetWorkoutPlanExercise], status_code=status.HTTP_200_OK)
async def get_workout_plan_exercises(
        plan_id: int,
        current_user: User = Depends(get_current_user),
        service: WorkoutPlanExerciseService = Depends(get_workout_plan_exercise_service),
):
    try:
        return await service.get_by_plan_id(plan_id=plan_id, user_id=current_user.id)
    except WorkoutPlanNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        ) from None

@router.delete("/{plan_id}/exercises/{plan_exercise_id}", status_code=status.HTTP_204_NO_CONTENT)
async def remove_exercise_from_plan(
    plan_id: int,
    plan_exercise_id: int,
    current_user: User = Depends(get_current_user),
    service: WorkoutPlanExerciseService = Depends(get_workout_plan_exercise_service),
):
    try:
        await service.delete(plan_id=plan_id, plan_exercise_id=plan_exercise_id, user_id=current_user.id)
    except WorkoutPlanNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        ) from None
    except WorkoutPlanExerciseNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan exercise not found",
        ) from None

@router.patch("/{plan_id}/exercises/{plan_exercise_id}", response_model=GetWorkoutPlanExercise, status_code=status.HTTP_200_OK)
async def update_plan_exercise(
    plan_id: int,
    plan_exercise_id: int,
    payload: UpdateWorkoutPlanExercise,
    current_user: User = Depends(get_current_user),
    service: WorkoutPlanExerciseService = Depends(get_workout_plan_exercise_service),
):
    try:
        return await service.update(plan_id=plan_id, plan_exercise_id=plan_exercise_id, user_id=current_user.id, data=payload)
    except WorkoutPlanNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan not found",
        ) from None
    except WorkoutPlanExerciseNotFoundError:
        raise HTTPException(
            status_code=status.HTTP_404_NOT_FOUND,
            detail="Workout plan exercise not found",
        ) from None
    except InvalidWorkoutPlanExerciseUpdateError:
        raise HTTPException(
            status_code=status.HTTP_400_BAD_REQUEST,
            detail="Invalid update data provided",
        ) from None