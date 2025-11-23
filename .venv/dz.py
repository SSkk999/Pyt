from datetime import datetime

# def decorators(func):
#     def wrapper(*args):
        
#         if not args:
#             print("немає аргументів")
#         else:
#             print("аргументи:"+str(args))
#         result = func(*args)
#         return(result)
#     return wrapper


# @decorators
# def suma(*args):
#     print(sum(args))

# suma(12,43,2,3,12,32,432,12,3323,44)


# def decorators(func):
#     def wrapper(*args):
        
#         now = datetime.now()
#         print(str(now.date()) + ":" +str(now.time()));
#         result = func(*args)
#         return(result)
#     return wrapper

# @decorators
# def suma(*args):
#     print(sum(args))

# suma(12,43,2,3,12,32,432,12,3323,44)



def decorators(func):
    def wrapper(*args):
        
        if(len(args) >= 1 ):
            print("Функцію виконано")
            result = func(*args)
            return(result)
        else:
             print("не можна виконати аргументи на нулю")
             return()
    return wrapper

@decorators
def suma(*args):
    print(sum(args))

suma()








