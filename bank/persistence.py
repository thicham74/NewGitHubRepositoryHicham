import json
import os


class DataManager:
    """
    Handles saving and loading banking data to a JSON file.
    Ensures data is not lost when the PyCharm program stops.
    """
    FILE_PATH = "data.json"

    @staticmethod
    def save_to_json(customers):
        """
        Converts a list of Customer objects into a JSON-friendly
        dictionary and saves it to a file.
        """
        data_to_save = []
        for cust in customers:
            cust_data = {
                "first_name": cust.first_name,
                "last_name": cust.last_name,
                "address": cust.address,
                "accounts": [
                    {"type": acc.account_type, "balance": acc.balance}
                    for acc in cust.accounts
                ]
            }
            data_to_save.append(cust_data)

        with open(DataManager.FILE_PATH, 'w') as f:
            json.dump(data_to_save, f, indent=4)

        # In a real 2026 app, you could also log this event
        print(f"--- Data successfully saved to {DataManager.FILE_PATH} ---")

    @staticmethod
    def load_from_json():
        """
        Reads the JSON file and returns a list of raw data.
        Returns an empty list if no file exists yet.
        """
        if not os.path.exists(DataManager.FILE_PATH):
            return []

        try:
            with open(DataManager.FILE_PATH, 'r') as f:
                return json.load(f)
        except (json.JSONDecodeError, IOError):
            return []
