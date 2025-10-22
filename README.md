NIMBUS UI AUTOMATION FRAMEWORK
---------------------------

**Repository Setup**
1. Download stable version of Python (e.g. 3.8) and latest Pycharm 
2. Download latest Git-Desktop application to clone the existing repository. 
3. Set Python Path into environment variable under user variable. 
4. Run in terminal "pip install -r requirements.txt" (It will install all required libraries).


**Allure Setup**
1. Allure report is an open source software, download the latest version of allure from its official website.
2. After downloading the allure in zip format, extract the zip file and put it into your C: Drive.
3. Set bin folder path into environment variable. (e.g. C:\allure-2.25.0\bin) 
4. To get allure reports, Note: Allure CLI requires Java Runtime Environment to be installed. 
5. Download and install stable version of java. (e.g. JAVA 11)
6. Add JAVA_HOME into environment variable under system variable.


**Generate allure report**
1. Run in terminal
   "behave Test/Login/login.feature"
   "behave -f allure_behave.formatter:AllureFormatter -o reports/ Test/Login/login.feature"

2. Open the command prompt from start,
   "allure serve 'location of reports file' "


**To Run Specific scenario Testcase**
1. Run in terminal
   "behave -f allure_behave.formatter:AllureFormatter -o reports/ Test/Login/login.feature --tags=elements_of_login_form"
   "behave -f allure_behave.formatter:AllureFormatter -o reports/ Test/Login/login.feature --tags=tagName1, tagName2"
   "behave -f allure_behave.formatter:AllureFormatter -o reports/ Test/Login/login.feature --tags=tagName1 --tags=tagName2"
   


**To Run all modules at once**


**Module & Command**
behave Test/Login/login.feature
behave Test/Login/
behave Test/Login/change_DataType.feature
behave Test/Login/Data_management/append_operation.feature

EDA-->
behave Test/Login/EDA/missing_value_imputation.feature
behave Test/Login/EDA/outlier_detection.featur
behave Test/Login/EDA/time_series_analysis.feature
behave Test/Login/EDA/prelimSteps_summary_stat.feature

FE-->
 $ behave Test/Login/FE/Numerical_transformation.feature

 SS-->
 $ behave Test/Login/Sampling/sampling.feature
 PYTHONPATH=.. behave Test/Login/Sampling_Segmentation/sampling.feature
 

HtmLReport 
pip install behave-html-formatter
behave -f behave_html_formatter:HTMLFormatter -o report.html Test\Login\login.feature


 behave -f behave_html_formatter:HTMLFormatter -o report.html Test/Login/EDA/statistical_test.feature

 
ME->
 behave -f behave_html_formatter:HTMLFormatter -o me_report.html Test/Login/ME/mi.feature