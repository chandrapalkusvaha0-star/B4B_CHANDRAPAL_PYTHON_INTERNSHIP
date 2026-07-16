default_settings = {"theme": "light", "language": "en", "notifications": True, "font_size": 14}
user_settings = {"theme": "dark", "font_size": 16}

final_settings = {**default_settings, **user_settings} # user overrides default
print("Final settings:", final_settings)