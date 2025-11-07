from flask import jsonify, abort
from service.models import Account
from service.common import status  # Usually contains HTTP_200_OK etc.

@app.route("/accounts/<int:account_id>", methods=["GET"])
def read_account(account_id):
    """
    Read an Account by ID
    """
    app.logger.info("Request to read account with id: %s", account_id)
    account = Account.find(account_id)
    if not account:
        abort(status.HTTP_404_NOT_FOUND, f"Account with id [{account_id}] not found.")
    return jsonify(account.serialize()), status.HTTP_200_OK
