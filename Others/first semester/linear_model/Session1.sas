PROC IMPORT OUT= Galton
            DATAFILE= '/home/u370684/GaltonSons.tab' 
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;



libname datasets '/home/u370684/';

PROC IMPORT OUT= datasets.Galton
            DATAFILE= '/home/u370684/GaltonSons.tab' 
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.Galton;
run;

proc summary data =datasets.Galton print;
	var father.cm son.cm;
run;



PROC IMPORT OUT= datasets.Galton
            DATAFILE= '/home/u370684/GaltonSons2.tab' 
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.Galton;
run;

proc summary data =datasets.Galton print;
	var father_cm son_cm;
run;

proc gplot data=datasets.Galton;
	plot son_cm*father_cm;
run;