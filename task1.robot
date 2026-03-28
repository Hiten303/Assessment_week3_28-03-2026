*** Settings ***
Library    SeleniumLibrary

*** Variables ***
${URL}    https://www.myntra.com/


*** Test Cases ***
Handle Myntra Product
    Open Browser    ${URL}    chrome
    Maximize Browser Window
    Sleep    3s

    Mouse Over    xpath=//a[@data-group="women"]
    Sleep    2s

    Click Element    xpath=//a[contains(text(),"Lehenga Cholis")]
    Sleep    3s

    Scroll Element Into View    xpath=//label[contains(text(),"Blue")]
    Sleep    2s

    Click Element    xpath=//label[contains(.,"Blue")]
    Sleep    3s

    ${product_name}=    Get Text    xpath=(//h3[contains(@class,"product-brand")])[1]
    Log To Console    Product Name: ${product_name}

    Sleep    3s
    Close Browser