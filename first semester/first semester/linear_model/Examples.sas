Libname datasets '\\Client\C$\Users\othas\Dropbox\Education\LIMO\Course2021\SAS';

/* Galton example*/

PROC IMPORT OUT= datasets.Galton
            DATAFILE= '\\Client\C$\Users\othas\Dropbox\Education\LIMO\Course2021\Data\GaltonSons.tab' 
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

/* the regression analysis */
/* first without any plots*/
proc reg data=datasets.Galton plots=none;
 	model son_cm=father_cm / clb alpha=0.05; 
run;

/* next with some plots*/
proc reg data=datasets.Galton plots=residuals;
 	model son_cm=father_cm / clb alpha=0.05; 
run;


/* here are some separate graphs*/

/* plotting the regression line */
/* first the model is fitted again and the predictions are saved to a dataset */
proc reg data=datasets.Galton;
 	model son_cm=father_cm / noprint; 
	output out=predictions p=predict;
run;
/* now we are ready to plot */
proc gplot data=predictions;
	plot son_cm*father_cm predict*father_cm / overlay;
	symbol1 c=red v=dot h=2 mode=include;
	symbol2 c=black i=join w=2 mode=include;
run;

/* confidence and prediction intervals */
proc reg data=datasets.Galton;
 	model son_cm=father_cm / p clm cli;
	plot son_cm*father_cm / pred conf; 
run;

/* prediction of height of son with a father of height 170cm */
/* to calculate prediction we first make a new dataset with father_cm=170 and 
   with a missing value for son_cm. this dataset is next merged with the 
   original dataset */

data newobs;
input father_cm son_cm;
datalines;
170 .
run;
data Galton2;
set datasets.Galton newobs;
run;
proc reg data=Galton2;
	model son_cm = father_cm /p clm cli alpha=0.01;
run;

/* DIAGNOSTICS */
/* residual plots */
/* plot of raw residuals with smoother */
proc reg data=datasets.Galton;
 	model son_cm=father_cm;
	output out=residuals r=resid;
run;
proc loess data=residuals;
	model resid=father_cm / smooth=0.75;
	ods output OutputStatistics=Results;
run;
proc sort data=Results;
	by father_cm;
run;
proc gplot data=Results;
	plot DepVar*father_cm Pred*father_cm / vref=0 overlay;
	symbol1 c=red v=dot h=1 mode=include;
	symbol2 c=black i=join w=2 mode=include;
run;

/* assess constancy of residual variance */
data vardiagnostics;
	set Results;
	absResid=abs(Residual);
run;

proc gplot data=vardiagnostics;
	plot absResid*father_cm;
run;
proc loess data=vardiagnostics;
	model absResid=father_cm / smooth=0.75;
	ods output OutputStatistics=vardiagnostics2;
run;
proc sort data=vardiagnostics2;
	by father_cm;
run;
proc gplot data=vardiagnostics2;
	plot DepVar*father_cm Pred*father_cm / overlay;
	symbol1 c=red v=dot h=1 mode=include;
	symbol2 c=black i=join w=2 mode=include;;
run;

/* The Lead Concentration example */

PROC IMPORT OUT= datasets.Lead
            DATAFILE= '\\Client\C$\Users\othas\Dropbox\Education\LIMO\Course2021\Data\Lead.tab' 
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.Lead;
run;


/* Some summary statistics */

proc summary data=datasets.Lead print;
	var MAXFWT Totyrs Ld73 Age;
run;

proc summary data=datasets.Lead print;
	class Sex;
	var MAXFWT Totyrs Ld73 Age Sex;
run;

proc freq data=datasets.Lead;
	tables Sex;
run;

/* The regression analysis with the additive model and some plots */

proc reg data=datasets.Lead plots=none;
	model MAXFWT=Ld73 Totyrs/ clb;
	plot residual.*predicted.;
	plot residual.*Ld73;
	plot residual.*Totyrs;
run;

proc reg data=datasets.Lead plots=residuals;
	model MAXFWT=Ld73 Totyrs/ clb;
	output out=work.resid r=resid p=pred;
run;

data work.LeadDiagnostics;
	set work.resid;
	AbsResid=abs(resid);
run;

proc gplot data=work.LeadDiagnostics;
	axis1 label="absolute residual";
	axis2 label="Lead concentration in 1973";
	plot AbsResid*Ld73;
	axix2 label="Total number of years";
	plot AbsResid*Totyrs;

run;

data datasets.Lead2;
	set datasets.Lead;
	Ld73_Totyrs=Ld73*Totyrs;
run;

proc reg data=datasets.Lead2;
	model MAXFWT=Ld73 Totyrs Ld73_Totyrs/ clb;
run;

proc glm data=datasets.Lead;
	model MAXFWT=Ld73 Totyrs Ld73*Totyrs;
run;

/* A slightly more complicated example */

proc glm data=datasets.Lead PLOTS =( DIAGNOSTICS RESIDUALS ( SMOOTH ));
	class Sex;
	model MAXFWT=Sex Ld73 Totyrs Ld73*Totyrs / solution;
run;

/* The Bloodpressure example */

PROC IMPORT OUT= datasets.BloodPressure
            DATAFILE= '\\Client\C$\Users\othas\Dropbox\Education\LIMO\Course2021\SAS\BloodPressure.csv' 
            DBMS=DLM REPLACE;
     DELIMITER=',';
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.BloodPressure;
run;


proc glm data=datasets.BloodPressure;
	class gender;
	model bp_reduction = dose gender dose*gender/ solution;
run;

