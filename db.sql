CREATE DATABASE crm;

USE crm;

CREATE TABLE leads (
    id INT AUTO_INCREMENT PRIMARY KEY,
    demo BOOLEAN,
    call_whatsapp BOOLEAN,
    referral BOOLEAN,
    enquiry_date DATE
);
