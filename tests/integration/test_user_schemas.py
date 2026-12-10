import pytest
from pydantic import ValidationError

from app.schemas.user import UserCreate, PasswordUpdate


def user_data(password="SecurePass123!"):
    return {
        "first_name": "Test",
        "last_name": "User",
        "email": "schema.test@example.com",
        "username": "schemauser",
        "password": password,
        "confirm_password": password
    }


def test_user_create_valid():
    user = UserCreate(**user_data())

    assert user.password == "SecurePass123!"
    assert user.confirm_password == "SecurePass123!"


def test_user_create_rejects_password_mismatch():
    data = user_data()
    data["confirm_password"] = "DifferentPass123!"

    with pytest.raises(ValidationError, match="Passwords do not match"):
        UserCreate(**data)


@pytest.mark.parametrize(
    "password, message",
    [
        ("securepass123!", "uppercase letter"),
        ("SECUREPASS123!", "lowercase letter"),
        ("SecurePass!!!", "digit"),
        ("SecurePass123", "special character"),
    ]
)
def test_user_create_password_strength(password, message):
    with pytest.raises(ValidationError, match=message):
        UserCreate(**user_data(password))


def test_user_create_password_strength_rejects_short_password():
    user = UserCreate.model_construct(
        **user_data("Ab1!xyz")
    )

    with pytest.raises(ValueError, match="at least 8 characters"):
        user.validate_password_strength()


def test_password_update_valid():
    password_update = PasswordUpdate(
        current_password="OldPass123!",
        new_password="NewPass123!",
        confirm_new_password="NewPass123!"
    )

    assert password_update.new_password == "NewPass123!"


def test_password_update_rejects_mismatch():
    password_update = PasswordUpdate.model_construct(
        current_password="OldPass123!",
        new_password="NewPass123!",
        confirm_new_password="DifferentPass123!"
    )

    with pytest.raises(ValueError, match="do not match"):
        password_update.verify_passwords()


def test_password_update_rejects_unchanged_password():
    password_update = PasswordUpdate.model_construct(
        current_password="SamePass123!",
        new_password="SamePass123!",
        confirm_new_password="SamePass123!"
    )

    with pytest.raises(ValueError, match="different from current password"):
        password_update.verify_passwords()
