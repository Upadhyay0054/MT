xpath_createProject_button = "//button[text()='+ Create Project' and @type='button']"

create_proj_page = "//*[@id='customized-dialog-title']"
xpath_projectname_textbox = "//input[@placeholder='Enter project name']"
xpath_description_textbox = "//textarea[@name='description' and @placeholder='Enter description']"

xpath_projecttype_dropdown = "//div[@id='mui-component-select-type']"
xpath_projecttype_list_dropdown = "//*[contains(@class,'MuiList-root') and (@role='listbox')]//li"

xpath_modeltype_dropdown = "//div[@id='mui-component-select-regulation']"
xpath_modelType_list_dropdown = "//ul[contains(@class,'MuiList-root')]//li"

xpath_submit_button = "//button[@type='button' and contains(text(), 'Submit')]"
xpath_prj_created_successfully = "(//div[contains(text(), 'Project created successfully')])[2]"
xpath_option_button = "//button[@aria-label='more']"
xpath_delete_button = "//li[normalize-space()='Delete project']"

delete_confirmation_path = "//button[contains(text(),'Yes')]"
deleted_msg_path = "//div[contains(text(),'Project deleted successfully')]"

project_overview_path = "//div[contains(text(),'Project Overview')]"

hello_path = "//*[contains(text(),'Hello,')]"