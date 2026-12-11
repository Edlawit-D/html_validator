import sys#to have the system run with the file we will be giving when we call it in the terminal using python stack.py index.html(sys.argv) and also exit when we want to terminate the program(sys.exit)
class Stack:
    def __init__(self):
        self.container= []
    def push(self,tag_name, line):
        self.container.append((tag_name, line))
    def pop(self):
        if self.is_empty():
            return None
        return self.container.pop()
    def peek(self):
        if self.is_empty():
            return None
        return self.container[-1]
    def is_empty(self):
        return len(self.container)==0
    def size(self):
        return len (self.container)
    def reverse(self):
        return self.container[::-1]#try [-1::]- it would return only the last element as a list
    def __str__(self):#this function allows print to display the stck contents cleanly
        return str(self.container)
    
def valid_attribute(attribute,line,tag_name):
    index=0 
    n=len(attribute)
    while index<n:
        while index<n and attribute[index].isspace():
            index+=1
        if index>=n:
            break
        before=index
        while index<n and (attribute[index].isalnum() or attribute[index] in "-_:"):
            index+=1
        if index==before:
            return f"line {line}: invalid attribute in <{tag_name}>."
        while index<n and attribute[index].isspace():
            index+=1
        if index>=n or attribute[index] != "=":
            return f"Line {line}: Attribute <{tag_name}> assignation expects = sign after the attribute name."
        index+=1
        while index<n and attribute[index].isspace():
            index+=1
        if index>=n or attribute[index] not in ("'",'"'):
            return f"Line {line}: attribute values expects quotations."
        quotation=attribute[index]
        index+=1
        while index<n and attribute[index]!=quotation:
            index+=1
        if index>=n:
            return f"line {line}: unfinished attribute at <{tag_name}>."
        index+=1
    return None        

def is_valid_HTML(html):
    stack=Stack()
    index=0 
    line=1 
    n=len(html)
    state="START"
    while index<n:
        if html[index]=="\n":
            line+=1
            index+=1
            continue
        if html[index]=="<":
            before=line
            if html.startswith("<!--",index):#search for "-->" starting from index+4 cause "<!--" has four characters and we want it to search starting from the end of it
                if (html.find("-->", index+4)==-1):
                    return f"error at line {line}, unclosed comment."
                line+=html[index : html.find("-->", index+4)+3].count("\n")
                index=html.find("-->", index+4)+3
                continue
            if (html[index:index+9].lower()=="<!doctype"):
                if html.find(">",index+9)!=-1:
                    parts=html[index+2 :html.find(">",index+9)].strip().split()
                    if len(parts) !=2 or parts[0].lower()!="doctype" or parts[1].lower()!="html" or state!="START":
                        return f"line {before}: Invalid or unexpected <!doctype html>."
                    line+=html[index:html.find(">",index+9)+1].count("\n")
                    state="SAW_DOCTYPE"
                    index=html.find(">",index+9)+1
                    continue
                return f"line {before}: unclosed DOCTYPE declaration."
            
            is_closing=False
            j=index+1
            if j<n and html[j]=="/":#checking if it is closing tag
                is_closing=True
                j+=1
            name_start=j
            while j<n and (html[j].isalnum() or html[j] in "-_"):
                j+=1
            tag_name=html[name_start:j].lower()
            if not tag_name:
                return f"line {before}: malformed tag or unescaped '<'."
            in_quote=None
            closed=False
            while j<n:
                if html[j]=="\n":
                    line+=1
                if in_quote:
                    if html[j]==in_quote:
                        in_quote=None
                else:
                    if html[j]in('"',"'"):
                        in_quote=html[j]
                    elif html[j]=="<":
                        return f"line{before}: unexpected '<' inside<{tag_name}>."
                    elif html[j]==">":
                        closed=True
                        break
                j+=1
            if not closed:
                return f"Line{before}: Unclosed tag <{tag_name}>."
            
            inner=html[name_start + len(tag_name) : j].strip()   
            if is_closing:
                if inner!="":
                    return f"Line {before}: closing tag </{tag_name}> can't have attributes."    
                if stack.is_empty():
                    return f"Error at line {line}, no opening tag before the closing tag provided."
                top_tag, top_line = stack.peek() 
                if top_tag != tag_name:
                    return f"Line {before}: expected </{top_tag}>, found </{tag_name}>."
                stack.pop()#how would it know it is the correct closing tag
                
                if tag_name=="head":
                    state="AFTER HEAD BEFORE BODY"
                elif tag_name=="body":
                    state="AFTER BODY"
                elif tag_name=="html":
                    state="AFTER HTML BEFORE ALL"
            else:
                is_self_closing=False
                if inner.endswith("/"):
                    is_self_closing=True
                    inner=inner[:-1].strip() 
                err=valid_attribute(inner, before, tag_name) 
                if err:
                    return err
                
                if tag_name=="html":
                    if state != "SAW_DOCTYPE":
                        return f"Line {before}: <html> must apear once after <!DOCTYPE html>"
                    state="IN HTML BEFORE HEAD"
                    stack.push(tag_name, before)
                elif tag_name=="head":
                    if state != "IN HTML BEFORE HEAD":
                        return f"Line {before}: <head> must be just after <html>."
                    state="IN HEAD"
                    stack.push(tag_name, before)
                elif tag_name=="body":
                    if state != "AFTER HEAD BEFORE BODY":
                        return f"Line {before}: <body> must apear once after <head>"
                    state="IN BODY"
                    stack.push(tag_name, before)
                else:
                    if state not in ("IN HEAD","IN BODY"):
                        return f"Line {before}: {tag_name} not allowed to be used outside <head> or <body>."
                    if tag_name not in {"br","hr","img","meta","link","input"}:
                        if is_self_closing:
                            return f"line {before}: requiring a separate closing tag <{tag_name}>."
                        stack.push(tag_name, before)
            index=j+1 
        
        else:
            start_line= line
            text_chars=[]
            while index < n and html[index] !="<":
                if html[index]=="\n":
                    line+=1
                text_chars.append(html[index])
                index+=1
                
            if "".join(text_chars).strip() != "":
                if state not in ("IN HEAD","IN BODY"):
                    return f"line {start_line}: Text not allowed outside <head> or <body> elements."
                if state=="IN HEAD" and stack.peek()[0]=="head":
                    return f"line {start_line}: Text not allowed to be directly inside head."
                 
    if not stack.is_empty():
        unclosed_tag, open_line= stack.peek() 
        return f"Line {open_line}: unclosed tag <{unclosed_tag}>."
    if state != "AFTER HTML BEFORE ALL":
        return "line 1:incomplete HTML document structure."
    return "VALID HTML"

if __name__=='__main__': 
    if len(sys.argv) !=2:
        print("how to use: python python file name.py html file.html")
        sys.exit(1)
    file_path=sys.argv[1]
    if not file_path.lower().endswith(".html"):
        print("Error: File must be in .html extension.")
        sys.exit(1)
        
    try:
        with open(file_path,'r',encoding='utf-8') as file:
            html_content = file.read()
    except Exception as e:
        print(f"error: could not open or read '{file_path}':{e}")
        sys.exit(1)
    
    print(is_valid_HTML(html_content))
            


