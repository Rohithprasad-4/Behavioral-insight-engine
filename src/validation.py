import pandas as pd


class DataValidator:

    @staticmethod
    def validate(df: pd.DataFrame):

        errors = []

        if df.isnull().sum().sum() > 0:
            errors.append("Missing values detected")

        if df.duplicated().sum() > 0:
            errors.append("Duplicate rows detected")

        if (df["steps"] < 0).any():
            errors.append("Negative steps found")

        if (df["sleep_hours"] < 0).any() or (
            df["sleep_hours"] > 24
        ).any():
            errors.append("Invalid sleep values")

        if (df["screen_time_hours"] < 0).any():
            errors.append("Negative screen time")

        if (df["deep_work_hours"] < 0).any():
            errors.append("Negative deep work values")

        if (df["exercise_minutes"] < 0).any():
            errors.append("Negative exercise values")

        return errors