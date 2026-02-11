# Write your code here.

def hello():
    return "Hello!"

def greet(name):
    return f"Hello, {name}!"

def calc(a, b, operation= "multiply"):
    
    try:
        if operation == "add":
            return a + b
        elif operation == "subtract":
            return a-b
        elif operation == "multiply":
            return a*b
        elif operation == "divide":
            return a/b
        elif operation == "modulo":
            return a%b
        elif operation == "int_divide":
            return a//b
        elif operation == "power":
            return a**b
    except ZeroDivisionError:
        return "You can't divide by 0!"   
    except TypeError:        
        return "You can't multiply those values!"
    
def data_type_conversion(value, data_type):
    try:
        if data_type == "int":
            return int(value)
        elif data_type == "float":
            return float(value)
        elif data_type == "str":
            return str(value)
    except ValueError:
        return f"You can't convert {value} into a {data_type}."

def grade(*args):
    try:
        average = sum(args) / len(args)

        if 90 <= average:
            return "A"
        elif 80 <= average < 90:
            return "B"
        elif 70 <= average < 80:
            return "C"
        elif 60 <= average < 70:
            return "D"
        else:
            return "F"

    except (TypeError, ValueError, ZeroDivisionError):
        return "Invalid data was provided." 

def repeat(string, count):
    result = ""
    try:
        for _ in range(count):
            result += string
        return result
    except TypeError:
        return "Invalid input."

def student_scores(mode, **kwargs):
    if mode == "best":
        for name, score in kwargs.items():
            if score == max(kwargs.values()):
                return name
    
    elif mode == "mean":
        average_score = sum(kwargs.values()) / len(kwargs)
        return average_score
    
    else :
        return "Invalid mode."
  
def titleize(string):
    try:
        words = string.split()
        titled_words = [word.capitalize() for word in words]
        little_words = {'a', 'on', 'an', 'the', 'of', 'is', 'in', 'and'}
        for i in range(1, len(titled_words) - 1):
            if titled_words[i].lower() in little_words:
                titled_words[i] = titled_words[i].lower()
        return ' '.join(titled_words)
    except AttributeError:
        return "Invalid input."

def hangman(secret_word, guesses):
    result = ""
    for char in secret_word:
        if char in guesses:
            result += char
        else:
            result += "_"
    return result

def pig_latin(sentence):
    try:
        vowels = "aeiouAEIOU"
        words = sentence.split()
        pig_latin_words = []
        
        for word in words:
            
            if word[0] in vowels:
                pig_latin_words.append(word + "ay")
                
            
            elif word.startswith("qu"):
                pig_latin_words.append(word[2:] +  "quay")
                
            else:
                i = 0
                while i < len(word) and word[i] not in vowels:
                
                    if word[i:i+2] == "qu":
                        i += 2
                        break
                    i += 1
                pig_latin_words.append(word[i:] + word[:i] + "ay")

                
        return ' '.join(pig_latin_words)
    except IndexError:
        return "Invalid input."
  