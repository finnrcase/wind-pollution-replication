
clear
drop _all
clear matrix
clear mata
set maxvar 11000
set matsize 11000

use "Valuing_the_Wind_Dataset.dta"
tsset index


********************************************************************************
* The specifications below are estimated using demeaned variables. To demean the
* data, each dependent and independent variable is regressed on the full set of
* FE -- 1,825 individual daily FE and 24*7*12*5 hourly FE, of which, 7*12*5 are
* dropped due to collinearity. Therefore, including a constant, there are
* N -(k + 1825 + 9660) degrees of freedom, where N is the number of observations
* and k is the number of demeaned regressors. Therefore, the reported standard
* errors must be adjusted to represent the appropriate DF. Each standard error
* must be multiplied by sqrt((N - k -1)/(N - k - 1825 - 9660)).
********************************************************************************

****************************************
** Table 3: Marginal Emissions Offset **
****************************************

n: newey tx_co2_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_nox_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_so2_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

n: newey tx_ok_co2_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_nox_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_so2_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

***********************************************
** Table 4: Marginal Gross Generation Offset **
***********************************************

n: newey tx_gload_coal_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_gload_cc_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_gload_gt_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_gload_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

n: newey tx_ok_gload_coal_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_gload_cc_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_gload_gt_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_gload_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

*********************************************
** Table 5: Marginal Net Generation Offset **
*********************************************

n: newey coal_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey gas_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey nuclear_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey hydro_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey other_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey supply_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

**********************************************************
** Figure 1: MEA by Wind/Load Levels (Appendix Table 3) **
**********************************************************

n: newey tx_ok_co2_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_nox_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_so2_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

***************************************************************
** Figure 2: Marginal Generation Avoided by Wind/Load Levels **
***************************************************************

n: newey tx_ok_gload_coal_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_gload_cc_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)
n: newey tx_ok_gload_gt_transform wind_transform wind2_transform wind3_transform wind_load_transform wind_load2_transform wind_load3_transform wind2_load_transform wind2_load2_transform wind2_load3_transform wind3_load_transform wind3_load2_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)

*******************************************************
** Appendix Table 2: Instrumental Variable Estimates **
*******************************************************

n: ivreg2 tx_ok_co2_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform (wind_transform = sw_speed_80_transform), bw(24) robust first
n: newey tx_ok_co2_transform wind_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform if (year==2007 | (year==2008 & month<10)), lag(24)

*******************************************************
** Appendix Table 1: Lagged Average Emissions Offset **
*******************************************************

n: newey tx_ok_co2_transform wind_transform wind_lag_diff_1_transform wind_lag_diff_2_transform wind_lag_diff_3_transform wind_lag_diff_4_transform wind_lag_diff_5_transform wind_lag_diff_6_transform load_transform load_lag1_transform load_lag2_transform load_lag3_transform load_lag4_transform load_lag5_transform load_lag6_transform load2_transform load2_lag1_transform load2_lag2_transform load2_lag3_transform load2_lag4_transform load2_lag5_transform load2_lag6_transform load3_transform load3_lag1_transform load3_lag2_transform load3_lag3_transform load3_lag4_transform load3_lag5_transform load3_lag6_transform spp_load_transform spp_load_lag1_transform spp_load_lag2_transform spp_load_lag3_transform spp_load_lag4_transform spp_load_lag5_transform spp_load_lag6_transform spp_load2_transform spp_load2_lag1_transform spp_load2_lag2_transform spp_load2_lag3_transform spp_load2_lag4_transform spp_load2_lag5_transform spp_load2_lag6_transform spp_load3_transform spp_load3_lag1_transform spp_load3_lag2_transform spp_load3_lag3_transform spp_load3_lag4_transform spp_load3_lag5_transform spp_load3_lag6_transform, lag(24)
n: newey tx_ok_nox_transform wind_transform wind_lag_diff_1_transform wind_lag_diff_2_transform wind_lag_diff_3_transform wind_lag_diff_4_transform wind_lag_diff_5_transform wind_lag_diff_6_transform load_transform load_lag1_transform load_lag2_transform load_lag3_transform load_lag4_transform load_lag5_transform load_lag6_transform load2_transform load2_lag1_transform load2_lag2_transform load2_lag3_transform load2_lag4_transform load2_lag5_transform load2_lag6_transform load3_transform load3_lag1_transform load3_lag2_transform load3_lag3_transform load3_lag4_transform load3_lag5_transform load3_lag6_transform spp_load_transform spp_load_lag1_transform spp_load_lag2_transform spp_load_lag3_transform spp_load_lag4_transform spp_load_lag5_transform spp_load_lag6_transform spp_load2_transform spp_load2_lag1_transform spp_load2_lag2_transform spp_load2_lag3_transform spp_load2_lag4_transform spp_load2_lag5_transform spp_load2_lag6_transform spp_load3_transform spp_load3_lag1_transform spp_load3_lag2_transform spp_load3_lag3_transform spp_load3_lag4_transform spp_load3_lag5_transform spp_load3_lag6_transform, lag(24)
n: newey tx_ok_so2_transform wind_transform wind_lag_diff_1_transform wind_lag_diff_2_transform wind_lag_diff_3_transform wind_lag_diff_4_transform wind_lag_diff_5_transform wind_lag_diff_6_transform load_transform load_lag1_transform load_lag2_transform load_lag3_transform load_lag4_transform load_lag5_transform load_lag6_transform load2_transform load2_lag1_transform load2_lag2_transform load2_lag3_transform load2_lag4_transform load2_lag5_transform load2_lag6_transform load3_transform load3_lag1_transform load3_lag2_transform load3_lag3_transform load3_lag4_transform load3_lag5_transform load3_lag6_transform spp_load_transform spp_load_lag1_transform spp_load_lag2_transform spp_load_lag3_transform spp_load_lag4_transform spp_load_lag5_transform spp_load_lag6_transform spp_load2_transform spp_load2_lag1_transform spp_load2_lag2_transform spp_load2_lag3_transform spp_load2_lag4_transform spp_load2_lag5_transform spp_load2_lag6_transform spp_load3_transform spp_load3_lag1_transform spp_load3_lag2_transform spp_load3_lag3_transform spp_load3_lag4_transform spp_load3_lag5_transform spp_load3_lag6_transform, lag(24)

******************************************************
** Appendix Table 1: Daily Average Emissions Offset **
******************************************************

collapse (sum) wind load spp_load tx_ok_co2 tx_ok_so2 tx_ok_nox, by(year month date)

gen julian = mdy(month, date, year)
gen day = dow(julian)
tab year, gen(y)
tab month, gen(m)
tab day, gen(d)

foreach k of numlist 1/5 {
	foreach i of numlist 1/12 {
		foreach j of numlist 1/7 {
			gen y`k'_m`i'_d`j' = y`k' * m`i' * d`j'
		}
	}
}

gen load2 = load^2
gen load3 = load^3
gen spp_load2 = spp_load^2
gen spp_load3 = spp_load^3
gen index = _n
tsset index

** Note:  The following models are estimated with non-demeaned data -- the reported degrees of freedom are accurate.

n: newey tx_ok_co2 wind load load2 load3 spp_load spp_load2 spp_load3 y1_m1_d1-y5_m12_d7, lag(7)
n: newey tx_ok_nox wind load load2 load3 spp_load spp_load2 spp_load3 y1_m1_d1-y5_m12_d7, lag(7)
n: newey tx_ok_so2 wind load load2 load3 spp_load spp_load2 spp_load3 y1_m1_d1-y5_m12_d7, lag(7)


********************************************************************************
** Estimation of AEA(K)
********************************************************************************

** Outsheet MEA coefficient estimates and covariance matrices for co2, nox, and so2

foreach i in co2 nox so2 {

	drop _all
	use "Valuing_the_Wind_Dataset.dta"
	
	** Note: Load is rescaled (divided by 10,000 MWh)

	replace wind_load_transform = wind_load_transform/10000
	replace wind2_load_transform = wind2_load_transform/10000
	replace wind3_load_transform = wind3_load_transform/10000
	
	replace wind_load2_transform = wind_load2_transform/(10000^2)
	replace wind2_load2_transform = wind2_load2_transform/(10000^2)
	replace wind3_load2_transform = wind3_load2_transform/(10000^2)
	
	replace wind_load3_transform = wind_load3_transform/(10000^3)
	replace wind2_load3_transform = wind2_load3_transform/(10000^3)
	replace wind3_load3_transform = wind3_load3_transform/(10000^3)
	
	replace load_transform = load_transform/10000
	replace load2_transform = load2_transform/(10000^2)
	replace load3_transform = load3_transform/(10000^3)
	
	tsset index

	n: newey tx_ok_`i'_transform wind_transform wind2_transform wind3_transform wind_load_transform wind2_load_transform wind3_load_transform wind_load2_transform wind2_load2_transform wind3_load2_transform wind_load3_transform wind2_load3_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)	
	
	** Note: Need to correction degrees of freedom -- multiply Var by (43794-19)/(43794-18-1825-9660)
	
	matrix define beta_raw = e(b)
	matrix define sigma_raw = (1.355641)*e(V)
	matrix define beta_`i' = beta_raw[1, 1..12]
	matrix define beta_`i' = beta_`i''
	matrix define sigma_`i' = sigma_raw[1..12, 1..12]

	drop _all
	svmat beta_`i'
	svmat sigma_`i'
	format beta_`i'1 - sigma_`i'12 %200.0g
	outsheet beta_`i'1 - sigma_`i'12 using "Parametric_Beta_Sigma_`i'.csv", comma replace
	drop _all

}

********************************************************************************

** Outsheet coefficients and covariance matrices for marginal external benefits

use "Valuing_the_Wind_Dataset.dta"
tsset index

** Note: Load is rescaled (divided by 10,000 MWh)

replace wind_load_transform = wind_load_transform/10000
replace wind2_load_transform = wind2_load_transform/10000
replace wind3_load_transform = wind3_load_transform/10000
	
replace wind_load2_transform = wind_load2_transform/(10000^2)
replace wind2_load2_transform = wind2_load2_transform/(10000^2)
replace wind3_load2_transform = wind3_load2_transform/(10000^2)
	
replace wind_load3_transform = wind_load3_transform/(10000^3)
replace wind2_load3_transform = wind2_load3_transform/(10000^3)
replace wind3_load3_transform = wind3_load3_transform/(10000^3)
	
replace load_transform = load_transform/10000
replace load2_transform = load2_transform/(10000^2)
replace load3_transform = load3_transform/(10000^3)
	
*** Low Cost Case:
*** CO2 = $32/ton

*** High Cost Case:
*** CO2 = $32/ton
*** NOx = $528.409/ton
*** SO2 = $3194.46/ton

n: newey external_low_transform wind_transform wind2_transform wind3_transform wind_load_transform wind2_load_transform wind3_load_transform wind_load2_transform wind2_load2_transform wind3_load2_transform wind_load3_transform wind2_load3_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)	
	
matrix define beta_raw = e(b)
matrix define sigma_raw = (1.355641)*e(V)
matrix define beta_low = beta_raw[1, 1..12]
matrix define beta_low = beta_low'
matrix define sigma_low = sigma_raw[1..12, 1..12]

n: newey external_high_transform wind_transform wind2_transform wind3_transform wind_load_transform wind2_load_transform wind3_load_transform wind_load2_transform wind2_load2_transform wind3_load2_transform wind_load3_transform wind2_load3_transform wind3_load3_transform load_transform load2_transform load3_transform spp_load_transform spp_load2_transform spp_load3_transform, lag(24)	
	
matrix define beta_raw = e(b)
matrix define sigma_raw = (1.355641)*e(V)
matrix define beta_high = beta_raw[1, 1..12]
matrix define beta_high = beta_high'
matrix define sigma_high = sigma_raw[1..12, 1..12]
	
drop _all
svmat beta_low
svmat beta_high
svmat sigma_low
svmat sigma_high
format beta_low1 - sigma_high12 %200.0g
outsheet beta_low1 - sigma_high12 using "Parametric_External_Beta_Sigma.csv", comma replace


********************************************************************************
**
** Calculate joint distribution of capacity factors and load
**
********************************************************************************

** Create joint distribution of (wind cap. factor, load)

** x is a (1600x1) vector of the wind capacity factor knots (x1,...x1,x2,...x2,...,x40,...x40)
** l is a (1600x1) vector of the load knots (d1,d2,...,d40,d1,d2,....,d40)
** density_vector is a (1600x1) vector of the density evaluated at (x_i, l_i)

clear
use "Valuing_the_Wind_Dataset.dta"

replace load = load/10000

kdens2 load cap_factor, n(40) saving(joint_distribution) replace
drop _all
use joint_distribution
mkmat d, matrix(density_vector)

** Note: Scale density vector to ensure density sums to 1
matrix define density_vector = density_vector * (0.003285483) 
mkmat _load, matrix(l)
mkmat _cap_factor, matrix(x)

** Minimum capacity factor is zero
foreach i of numlist 1/40 {
	matrix define x[`i',1] = 0
}

drop _all

foreach k of numlist 0 1000 2000 3000 4000 5000 6000 7000 8000 9000 10000 {
	foreach i of numlist 1/1600 {
		matrix define weights_`k'_`i' = (1, 2*`k'*x[`i',1], 3*(`k'*x[`i',1])^2, l[`i',1], 2*l[`i',1]*`k'*x[`i',1], 3*l[`i',1]*(`k'*x[`i',1])^2,  l[`i',1]^2, 2*l[`i',1]^2*`k'*x[`i',1], 3*l[`i',1]^2*(`k'*x[`i',1])^2, l[`i',1]^3, 2*l[`i',1]^3*`k'*x[`i',1], 3*l[`i',1]^3*(`k'*x[`i',1])^2)
	}
	matrix define weights_`k' = (weights_`k'_1)
	foreach i of numlist 2/1600 {
		matrix define weights_`k' = (weights_`k' \ weights_`k'_`i')
	}
}	

svmat x
svmat l
svmat density_vector
svmat weights_0
svmat weights_1000
svmat weights_2000
svmat weights_3000
svmat weights_4000
svmat weights_5000
svmat weights_6000
svmat weights_7000
svmat weights_8000
svmat weights_9000
svmat weights_10000
format x1-weights_1000012 %200.0g
outsheet x1-weights_1000012 using "Parametric_Wind_Distribution_and_Weights.csv", comma replace

drop _all


********************************************************************************

** Create joint distribution of (wind cap. factor, load)

** x is a (1600x1) vector of the capacity factor knots (x1,...x1,x2,...x2,...,x40,...x40)
** l is a (1600x1) vector of the load knots (d1,d2,...,d40,d1,d2,....,d40)
** density_vector is a (1600x1) vector of the pdf of (x_i,d_j)

clear
use "Valuing_the_Wind_Dataset.dta"

replace load = load/10000

kdens2 load solar_cap_factor, n(40) saving(joint_distribution) replace
drop _all
use joint_distribution
mkmat d, matrix(density_vector)
** Note: Scale density vector to ensure density sums to 1
matrix define density_vector = density_vector * (0.0034240008765442)
mkmat _load, matrix(l)
mkmat _solar_cap_factor, matrix(x)
** Minimum capacity factor is zero
foreach i of numlist 1/80 {
	matrix define x[`i',1] = 0
}
** Maximum capacity factor is one
foreach i of numlist 1561/1600 {
	matrix define x[`i',1] = 1
}

drop _all

foreach k of numlist 0 1000 2000 3000 {
	foreach i of numlist 1/1600 {
		matrix define weights_`k'_`i' = (1, 2*`k'*x[`i',1], 3*(`k'*x[`i',1])^2, l[`i',1], 2*l[`i',1]*`k'*x[`i',1], 3*l[`i',1]*(`k'*x[`i',1])^2,  l[`i',1]^2, 2*l[`i',1]^2*`k'*x[`i',1], 3*l[`i',1]^2*(`k'*x[`i',1])^2, l[`i',1]^3, 2*l[`i',1]^3*`k'*x[`i',1], 3*l[`i',1]^3*(`k'*x[`i',1])^2)
	}
	
	matrix define weights_`k' = (weights_`k'_1)

	foreach i of numlist 2/1600 {
		matrix define weights_`k' = (weights_`k' \ weights_`k'_`i')
	}
		
}	

svmat x
svmat l
svmat density_vector
svmat weights_0
svmat weights_1000
svmat weights_2000
svmat weights_3000
format x1-weights_300012 %200.0g
outsheet x1-weights_300012 using "Parametric_Solar_Distribution_and_Weights.csv", comma replace


