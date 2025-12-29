/* Question 1 */
/* open dataset in Excel: variable bp.reduction */


/* Question 2 */
libname datasets '/home/u370684/';

options validvarname=v7;
proc import DATAFILE= '/home/u370684/BloodPressure.csv' 
            OUT= datasets.bloodpressure
            DBMS=csv replace;
     GETNAMES=YES;
     DATAROW=2; 
RUN;



/* Question 3 */
proc print data=datasets.bloodpressure;
run;



/* Question 4 */
proc summary data=datasets.bloodpressure print;
	var gender dose bp_reduction;
run;



/* Question 5 */
proc sgplot data=datasets.bloodpressure;
	vbox bp_reduction / category=dose;
run;

proc sgplot data=datasets.bloodpressure;
	vbox bp_reduction / GROUP=dose;
run;

/* difference between category and group: extra example */
proc sgplot data=datasets.bloodpressure;
	vbox bp_reduction / category=dose group=gender;
run;

proc sgplot data=datasets.bloodpressure;
	vbox bp_reduction / category=gender group=dose;
run;



/* Question 6 */
/* solution in class */
proc univariate data=datasets.bloodpressure freq;
	var gender dose;
run;

proc univariate data=datasets.bloodpressure freq;
	var dose;
	by gender;
run;                           /* LOG WINDOW, only gender=0 with N=3, data not sorted according to gender */

proc univariate data=datasets.bloodpressure freq;
	var dose;
	class gender;
run;

/* alternative with proc freq, shorter, less redundant output */
proc freq data=datasets.bloodpressure;
	table gender dose gender*dose;
run;



/* Question 7 */
proc univariate data=datasets.bloodpressure;
	var bp_reduction;
run;



/* Question 8 */
proc summary data=datasets.bloodpressure print;
	var bp_reduction;
	by dose;
run;



/* Question 9 */
proc summary data=datasets.bloodpressure print;
	var bp_reduction;
	by gender;
run;                           /* LOG WINDOW, same problem as with proc univariate */

proc summary data=datasets.bloodpressure print;
	var bp_reduction;
	class gender;
run;

/* other solution without class statement */
/* first sort dataset, save as new dataset bp_sorted */
proc sort data=datasets.bloodpressure out=bp_sorted;
	by gender;
run;

proc print data=bp_sorted;
run;

proc summary data=bp_sorted print;
	by gender;
	var bp_reduction;
run;

/* add extra summary measures */
proc summary data=datasets.bloodpressure min q1 median q3 max mean std print;
	var bp_reduction;
	class gender;
run;

/* alternative to proc summary: proc means */
proc means data=datasets.bloodpressure n mean max min range std;
	var bp_reduction;
	class gender;
run;

