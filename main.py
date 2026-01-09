from pyscript import document, display



def compute_average(e): # we put e here for event handling
    num1 = float(document.getElementById("input1").value)
    num2 = float(document.getElementById("input2").value)
    average = (num1 + num2) // 2  # average calculation
    if average < 75:
        result = f"Average: {average} - Expect public execution in 14 days. (public execution of uninterupted fun learning!)"
        # the thing i added is below
    elif average < 90:
        result = f"Average: {average} - Passed with probation."
    else:
        result = f"Average: {average} - Passed with Distinction"
    display(result, target="output1")
