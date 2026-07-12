import bcrypt


# ==========================================================
# HASH PASSWORD
# ==========================================================

def hash_password(password: str) -> str:
    """
    Convert a plain password into a secure bcrypt hash.

    Parameters
    ----------
    password : str

    Returns
    -------
    str
    """

    password_bytes = password.encode("utf-8")

    salt = bcrypt.gensalt()

    hashed = bcrypt.hashpw(
        password_bytes,
        salt
    )

    return hashed.decode("utf-8")


# ==========================================================
# VERIFY PASSWORD
# ==========================================================

def verify_password(
    plain_password: str,
    hashed_password: str
) -> bool:
    """
    Verify whether the entered password matches
    the stored bcrypt hash.
    """

    return bcrypt.checkpw(
        plain_password.encode("utf-8"),
        hashed_password.encode("utf-8")
    )


# ==========================================================
# TEST
# ==========================================================

if __name__ == "__main__":

    print("=" * 60)
    print("Password Security Test")
    print("=" * 60)

    password = "SevaSetu@123"

    print(f"Original Password : {password}")

    hashed = hash_password(password)

    print(f"\nHashed Password :\n{hashed}")

    print("\nVerifying Correct Password...")

    if verify_password(password, hashed):

        print("Password Verified Successfully")

    else:

        print("Verification Failed")

    print("\nVerifying Wrong Password...")

    if verify_password("WrongPassword", hashed):

        print("Verification Failed")

    else:

        print("Wrong Password Rejected")

    print("=" * 60)