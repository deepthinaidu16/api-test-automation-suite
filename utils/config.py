import os

from dotenv import load_dotenv

# Loads variables from a .env file in the project root into the environment,
# if one exists. Real environment variables (e.g. already-exported in the
# shell) always take precedence and are never overridden.
load_dotenv()

BASE_URL = "https://reqres.in/api"

# reqres.in requires an "x-api-key" header on every request. Get a free key
# at https://app.reqres.in/api-keys and set it via REQRES_API_KEY (shell
# export or .env file — see README). The placeholder below will result in
# 401 "missing_api_key" responses from the live API until a real key is set.
API_KEY = os.environ.get("REQRES_API_KEY", "reqres-free-v1")
