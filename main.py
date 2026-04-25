from groq import generate_response
import time
def main():
    print('===Temperature Experiment===')
    while True:
        prompt=input('\n Enter your prompt:(type exit to quit):')
        if prompt.lower()=='exit':
            break
        try:
            temperature=float(input("Enter temperature between (0.0-1.0)"))
        except ValueError:
            print("Must be within 0.0 to 0.7")
            continue #ask another time to enter input
        print("\n Ai's response \n")
        result=generate_response(prompt,temperature)
        print(result)
        print('===')
if __name__=="__main__":
    main()