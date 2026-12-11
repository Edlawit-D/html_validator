# HTML Validator
* **In this project, we have worked on a python file which can check whether an html file is valid and functional or not, based on the syntax used in opening and closing tags and elements and also defining attributes. 
* **It return a message if there is specially syntactically error with the specific line that the error is occuring and specifically what the cause is.

# Features and requirements implemented

* **It uses the logic of Stack while validating the html file and if clause and while loops in validating attributes.

* ** tracks line and number of the html file using while loop and stores opening tags using stack container having the  pop() function in use when there is the closing tag and we finally want it to be checked as valid.

* ** Also it checks the string hierarchy of the html tags (DOCTYPE --> html --> head --> body)

# prerequisites and setup need in running the file
* ** To run this project, python 3.8+ is needed

# How to run
* ** to run the code, run "python the python file.py and the html file.html" command is used at the terminal. The expected outcoe while doing this would be "VALID HTML" for a valid html file and the error message provided at the python file if the html file is not valid or has any syntactical error

# Some Examples
* Given an html file containing exactly the following code syntax:
* "<!DOCTYPE html>
<html lang="en">
<head>
    <meta charset="UTF-8">
    <meta name="viewport" content="width=device-width, initial-scale=1.0">
    <title>Document</title>
</head>
<body>
<div>
    <p>some text<span>another text</span></p>
</div>
<!--comment inside-->  
</body>
</html>
<!--comment outside-->"

* **Having all the necessary syntaxes correctly, then run "python html_validator.py and the index.html" at the terminal would return "VALID HTML"

* ** Having any issue, for instance,

*lacking <html> would  return "Line 3: <head> must be just after <html>."

* Having unclosed tags or elements or closing a tag that was declared before another tag which is not self closing, at the last code,
    <p>some text<span>another text</p></span>
    output: Line 10: expected </span>, found </p>.

* if there exists an unclosed comment inside or outside the <html> tag,
    <!--comment inside 
    or <!--comment outside
    output: "Line 9: unclosed tag <body>." --- since all the lines under it are taken as comments it assumes them all as comment and assume that <body> tag is not closed. or
    "line 15: unclosed comment." -- since there is nothing under it, there would be no effect it would do to other tags just an unclosed comment error, respectively.

# design and archtechture overview

* ** uses a library called sys: ensures the file to be read is in .html file extension, then reads the file using sys.argv and terminates the processing using sys.exit when there is an exception of the file is unreadable.

* ** Attribute validation: checks whether the attributes inside the tags or elements are in key='value' or key="value" pair.

* ** Uses LIFO tag and structure validation: pushes the opening tags that are not self closing into stacks and uses pop() when it encounter the appropriate closing tags respectively.

# complexity or big O analysis

* ** Time complexity: would be O(n) for is_valid_html function, since each character in the html file are scanned and checked. And, O(1) for the stack perations mentioned or declared at class Stack(push, pop, peek, is_empty...)

* ** space complexity: would be 0(n) in the worst case of storing the contents of the file

# Project Structure

* **The overall project folder contains the following files:

* html_validator.py: which is where the main logic of vlidation resides and also contains class Stack which has the major methods used in the validation process.

* valid.html: An html file which has an output of "VALID HTML", since it fulfills all the possible errors.

* invalid.html: An html file containing all possible scenarios that may return error, so that the grador would check the functionality of the over all program by commenting out all the other exceptional cases while checking for the output of a case.

# Done by

Name: Edlawit Desalegn
Id No: UGR/4703/17
Section 1









