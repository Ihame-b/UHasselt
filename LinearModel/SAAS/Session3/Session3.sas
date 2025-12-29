libname datasets '/home/u370684/';

/* The Lead Concentration example */
PROC IMPORT DATAFILE= '/home/u370684/Lead.tab' 
            OUT= datasets.Lead
            DBMS=DLM REPLACE;
     DELIMITER='09'x;
     GETNAMES=YES;
     DATAROW=2; 
RUN;

proc print data=datasets.Lead;
run;




/* Some summary statistics */
proc summary data=datasets.Lead print;
	var MAXFWT Totyrs Ld73 Age Sex;
run;

proc freq data=datasets.Lead;
	tables Sex;
run;

proc summary data=datasets.Lead print;
	class Sex;
	var MAXFWT Totyrs Ld73 Age;
run;




/* Regression analysis with an additive model and some plots */
/* standard plots */
proc reg data=datasets.Lead plots=residuals;
	model MAXFWT=Ld73 Totyrs/ clb;
run;

/* customized plots with proc reg */
proc reg data=datasets.Lead plots=none;
	model MAXFWT=Ld73 Totyrs/ clb;
	plot residual.*predicted.;
	plot residual.*Ld73;
	plot residual.*Totyrs;
run;

/* plots with proc sgplot */
proc reg data=datasets.Lead plots=none;
	model MAXFWT=Ld73 Totyrs/ clb;
	output out=work.resid r=resid p=pred;
run;
proc sgplot data=work.resid;
	scatter y=resid x=pred;
	refline 0 / axis = y;
run;
proc sgplot data=work.resid;
	scatter y=resid x=Ld73;
	refline 0 / axis = y;
run;
proc sgplot data=work.resid;
	scatter y=resid x=Totyrs;
	refline 0 / axis = y;
run;

/* more plots */
data work.LeadDiagnostics;
	set work.resid;
	AbsResid=abs(resid);
run;
proc sgplot data=work.LeadDiagnostics;
	scatter y=AbsResid x=Ld73;
	xaxis label="Lead concentration in 1973";
	yaxis label="absolute residual";
run; 
proc sgplot data=work.LeadDiagnostics;
	scatter y=AbsResid x=Totyrs;
	xaxis label="Total number of years";
	yaxis label="absolute residual";
run; 




/* add interaction term */
/* for proc reg: create interaction */
data datasets.Lead2;
	set datasets.Lead;
	Ld73_Totyrs=Ld73*Totyrs;
run;
proc reg data=datasets.Lead2;
	model MAXFWT=Ld73 Totyrs Ld73_Totyrs/ clb;
run;

/* in proc glm, use * or | */
proc glm data=datasets.Lead;
	model MAXFWT=Ld73 Totyrs Ld73*Totyrs/ clparm;
run;
proc glm data=datasets.Lead;
	model MAXFWT=Ld73 | Totyrs / clparm;
run;
/* proc glm default without diagnostic plots, add PLOTS option */
proc glm data=datasets.Lead PLOTS =( DIAGNOSTICS RESIDUALS);
	model MAXFWT=Ld73 Totyrs Ld73*Totyrs/ clparm;
run;




/* A slightly more complicated example */
/* Include a categorical variable */
proc glm data=datasets.Lead PLOTS =( DIAGNOSTICS RESIDUALS ( SMOOTH ));
	class Sex;
	model MAXFWT=Sex Ld73 Totyrs Ld73*Totyrs;
run;

/* previous code has no parameter estimates */
/* ask for it explicitly */
proc glm data=datasets.Lead PLOTS =( DIAGNOSTICS RESIDUALS ( SMOOTH ));
	class Sex;
	model MAXFWT=Sex Ld73 Totyrs Ld73*Totyrs / solution;
run;
/* both levels of SEX in model matrix - X'X not full rank */




/* The Bloodpressure example */
options validvarname=v7;
PROC IMPORT OUT= datasets.BloodPressure
            DATAFILE= '/home/u370684/BloodPressure.csv' 
            DBMS=DLM REPLACE;
     DELIMITER=',';
     GETNAMES=YES;
     DATAROW=2; 
RUN;
proc print data=datasets.BloodPressure;
run;

/* gender categorical and dose continuous */
proc glm data=datasets.BloodPressure;
	class gender;
	model bp_reduction = dose gender / solution;
run;

/* add interaction term */
proc glm data=datasets.BloodPressure;
	class gender;
	model bp_reduction = dose gender dose*gender/ solution;
run;

/* change reference category */
proc glm data=datasets.BloodPressure;
	class gender(ref="0");
	model bp_reduction = dose gender dose*gender/ solution;
run;

/* dose categorical instead of continuous */
proc glm data=datasets.BloodPressure;
	class gender dose;
	model bp_reduction = dose gender dose*gender/ solution;
run;
