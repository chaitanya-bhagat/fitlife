from pydantic import BaseModel, ConfigDict, Field

class CreateWorkoutPlanExercise(BaseModel):
    exercise_id: int = Field(gt=0)
    sets: int = Field(gt=0)
    reps: int = Field(gt=0)
    position: int = Field(gt=0)

class GetWorkoutPlanExercise(BaseModel):
    id: int
    workout_plan_id: int
    exercise_id: int
    sets: int
    reps: int
    position: int

    model_config = ConfigDict(from_attributes=True)

class UpdateWorkoutPlanExercise(BaseModel):
    sets: int | None = Field(default=None, gt=0)
    reps: int | None = Field(default=None, gt=0)
    position: int | None = Field(default=None, gt=0)