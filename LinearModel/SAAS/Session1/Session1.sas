/* import any datafile and convert to SAS datatype */
PROC IMPORT DATAFILE= '/home/u370684/GaltonSons.tab' 
            OUT= Galton
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;
/* data is stored as "Galton" in Library "Work" - will be lost after Sign Out */
/* this is now a SAS-datafile with extension sas7bdat */
/* change DBMS and DELIMITER for other file types, eg csv, txt */
/* see SAS help at   documentation.sas.com  */



/* create Library "datasets" where data can be stored for later access
 /home/u370684/ is the location, with u370684 my user number 
 change this to yours, see right bottom corner */
libname datasets '/home/u370684/';

PROC IMPORT DATAFILE= '/home/u370684/GaltonSons.tab' 
            OUT= datasets.Galton
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;
/* now data is stored as "Galton" in Library "datasets" for use in later sessions */



/* view data, always specify full location of dataset, including Library if different from "Work" */
proc print data=datasets.Galton;
run;



/* summary measures of the variables in "var" statement */
proc summary data=datasets.Galton print;
	var father.cm son.cm;
run;
/* error message in LOG window because dots are not allowed in variable names */



/* make valid variable names when importing data */
/* v7: 32 mixed-case alphanumeric characters, invalid characters are changed to underscores */
options validvarname=v7;
PROC IMPORT DATAFILE= '/home/u370684/GaltonSons.tab' 
            OUT= datasets.Galton
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.Galton;
run;

proc summary data=datasets.Galton print;
	var father_cm son_cm;
run;



/* make some basic plots to explore the data */
proc sgplot data=datasets.Galton;
	scatter x=father_cm y=son_cm;
run;

proc sgplot data=datasets.Galton;
	hbox father_cm;
run;

proc sgplot data=datasets.Galton;
	histogram son_cm;
	density son_cm;
run;

proc sgplot data=datasets.Galton;
 	histogram son_cm;
	histogram father_cm / transparency=0.2;
run;



/* add title and axis labels */
title 'Histogram'; 
proc sgplot data=datasets.Galton;
 	histogram son_cm;
	histogram father_cm / transparency=0.2;
	xaxis label="Length (in cm)";
run;

title 'Scatterplot';
proc sgplot data=datasets.Galton;
	scatter x=father_cm y=son_cm;
	xaxis label="Length of father (in cm)";
	yaxis label="Length of son (in cm)";
run;

