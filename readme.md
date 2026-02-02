book manager
REPL -- read, evaluate, print, loop

repl - entry point

domain  -- definitions for models, 
services -- 
repositories -- data access layer

domain -> services -> repl
       -> Repositories -> services
       Repositories -> repl



TO RUN:
Make sure you're in the working directory of the app and activate environment:
>>>poetry env activate
then run the application by typing:
>>>poetry run py -m src.repl

