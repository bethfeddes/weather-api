import requests
from abc import ABC, abstractmethod


"""" Abstract base class for API calls. """
class ABCBaseAPI(ABC):
    def __init__(self, base_url, params, timeout=10):
        ''' Initialize the ABCBaseAPI class with the base URL, parameters, and timeout.'''
        self.__base_url = base_url
        self.__params = params
        self.__timeout = timeout
        self.__status = -1
        self.__message = None

    
    def get_api(self):
        ''' Make a GET request to the API and return the JSON response as a Python dictionary.'''
        try:
            resp = requests.get(self.__base_url, 
                                params=self.__params, 
                                timeout=self.__timeout)


            resp.raise_for_status() # 400 and 500 errors

            data = resp.json() # Store the JSON response in a variable
            if not data:
                raise LookupError("The API returned an empty response.")
        except requests.exceptions.RequestException as e:
            self.__message = f"A nework/HTTP error occurred."
            return None
        except LookupError as e:
            self.__message = e
            return None
        except ValueError:
            self.__message = "The response could not be parsed as JSON."
            return None
        else:
            self.__status = resp.status_code # Store the status code in the instance variable
            return resp.json() # Return the JSON response as a Python dictionary

    @property
    def status(self):
        ''' Return the status code of the API response.'''
        return self.__status
    
    @property
    def message(self):
        ''' Return the message of the API response.'''
        return self.__message
    
    @abstractmethod
    def call_api(self):
        ''' Ensure all inherited classes implement call_api'''
