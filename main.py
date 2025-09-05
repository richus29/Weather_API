#Python Weather API app
import sys
import requests
from PyQt5.QtWidgets import (QApplication, QWidget, QLabel, QLineEdit, 
                             QPushButton, QVBoxLayout)

#used for alignment
from PyQt5.QtCore import Qt

class WeatherApp(QWidget):
        def __init__(self):
                super().__init__()
                #promt to enter a city
                self.city_label = QLabel("Enter city name", self)
                self.city_input = QLineEdit(self)
                self.get_Weather_button = QPushButton("Get Weather", self)
                self.temperature_label = QLabel(self)
                self.emoji_label = QLabel(self)
                self.description_label = QLabel(self)
                self.initUI()

        def initUI(self):
                self.setWindowTitle("Weather App")   

                vbox = QVBoxLayout()
                vbox.addWidget(self.city_label)
                vbox.addWidget(self.city_input)
                vbox.addWidget(self.get_Weather_button)
                vbox.addWidget(self.temperature_label)
                vbox.addWidget(self.emoji_label)
                vbox.addWidget(self.description_label)

                self.setLayout(vbox)

                self.city_label.setAlignment(Qt.AlignCenter)
                self.city_input.setAlignment(Qt.AlignCenter)
                self.temperature_label.setAlignment(Qt.AlignCenter)
                self.emoji_label.setAlignment(Qt.AlignCenter)
                self.description_label.setAlignment(Qt.AlignCenter)

                self.city_label.setObjectName("city_label")
                self.city_input.setObjectName("city_input")
                self.get_Weather_button.setObjectName("get_Weather_button")
                self.temperature_label.setObjectName("temperature_label")
                self.emoji_label.setObjectName("emoji_label")
                self.description_label.setObjectName("description_label")

                self.setStyleSheet("""
                        QLabel, QPushbutton{
                                font-family: calibri;
                        }
                        QLabel#city_label{
                                font-size: 40px;
                                font-style: italic;
                        }
                        QLineEdit#city_input{
                                font-size: 40px;
                        }
                        QPushButton#get_Weather_button{
                                font-size: 30px;
                                font-weight: bold;
                        }
                        QLabel#temperature_label{
                                font-size: 75px;
                        }
                        QLabel#emoji_label{
                                font-size: 100px;
                                font-family: Segoe UI emoji;
                        }
                        QLabel#description_label{
                                font-size: 50px;
                        }
                """)

                #make a button clicke event for the weather button
                self.get_Weather_button.clicked.connect(self.get_weather)
        
        def get_weather(self):
                api_key = "0129e5ac6348f164bfc5d28d4a1652ba"
                city = self.city_input.text()
                url = f"https://api.openweathermap.org/data/2.5/weather?q={city}&appid={api_key}"

                try:
                        response = requests.get(url)
                        #will raise an exception if there are any http errors
                        response.raise_for_status()
                        #converts data to json format in output terminal
                        data = response.json()

                        if data["cod"] == 200:
                                self.display_weather(data)
                #any http error from 400-500
                #example, if inputed city not found, etc
                except requests.exceptions.HTTPError:
                        match response.status_code:
                                case 400:
                                        self.display_error("Bad request:\nPlease check your input")
                                case 401:
                                        self.display_error("Unauthorised:\nInvalide Api key")
                                case 403:
                                        self.display_error("Forbidden:\nAccess is denied")
                                case 404:
                                        self.display_error("Not found:\nCity not found")
                                case 500:
                                        self.display_error("Internal server error:\nPlease try again later")
                                case 502:
                                        self.display_error("Bad Gateway:\nInvalid response from the server")
                                case 503:
                                        self.display_error("Service Unavailable:\nServer is down")
                                case 504:
                                        self.display_error("gateway Timeout:\nNo response from the server")
                                case _:
                                        self.display_error("HTTP error occured:\n{http_error}")

                except requests.exceptions.ConnectionError:
                        self.display_error("Connection error:\nCheck your internet connection")
                
                except requests.exceptions.Timeout:
                        self.display_error("Timeout Error:\nThe request timed out")

                except requests.exceptions.TooManyRedirects:
                        self.display_error("Too many Redirects:\nCheck the URL")

                #if network problem or url problem arises
                except requests.exceptions.RequestException as req_error:
                        self.display_error(f"Request Error:\n{req_error}")

        def display_error(self, message):
                self.temperature_label.setStyleSheet("font-size: 30px;")
                self.temperature_label.setText(message)
                self.emoji_label.clear()
                self.description_label.clear()

        def display_weather(self, data):
                self.temperature_label.setStyleSheet("font-size: 75px;")
                #in the main are multiple temperatures stored so have to choose the temp key there too
                temperature_k = data["main"]["temp"]
                temperature_c = temperature_k - 273.15
                #temperature_f = (temperature_k *9/5) -459.67
                weather_id = data["weather"][0]["id"]
                weather_description = data["weather"][0]["description"]
                self.temperature_label.setText(f"{temperature_c:.0f}C")
                self.emoji_label.setText(self.get_weather_emoji(weather_id))
                self.description_label.setText(weather_description)
                
                #in case any data is needed, enter a city name and in the output terminal will be a json dictionary for all keys and values
                #print(data)

        @staticmethod
        def get_weather_emoji(weather_id):
                if 200 <= weather_id <= 232:
                        return "⛈"
                elif 300 <= weather_id <= 321:
                        return "🌦"
                elif 500 <= weather_id <= 531:
                        return "🌧"
                elif 600 <= weather_id <= 622:
                        return "❄"
                elif 701 <= weather_id <= 741:
                        return "🌫"
                elif weather_id == 762:
                        return "🌋"
                elif weather_id == 771:
                        return "🌫"
                elif weather_id == 781:
                        return "🌪"
                elif weather_id == 800:
                        return "☀"
                elif 801 <= weather_id <= 804:
                        return "☁"
                else:
                        return ""

if __name__ == "__main__":
        #if would have command line arguments, the this is how they would be sent
        app = QApplication(sys.argv)
        weather_app = WeatherApp()
        weather_app.show()
        sys.exit(app.exec_())
