# Campus Help Desk Ticket Sorter

A supervised machine learning project built with Python and Scikit-learn that classifies student campus complaints into the appropriate administrative department, assigns a rule-based priority level, generates unique ticket IDs, and provides an interactive Gradio web interface.


## Project Overview

Campus help desks often receive high volumes of unstructured student complaints ranging from broken hostel facilities to portal login errors. This system automates ticket routing using Natural Language Processing (TF-IDF) and compares three supervised text classification algorithms:

1. **Multinomial Naive Bayes**
2. **Logistic Regression**
3. **Linear Support Vector Machine (LinearSVC)**

### Supported Department Categories
* **IT Support** — Student portal access, passwords, account lockouts, university website issues
* **Hostel Maintenance** — Electricity, plumbing/leaks, air conditioning, doors, windows, sanitation
* **Finance** — School fees confirmation, payment receipts, failed/duplicate transactions, invoices
* **Academic Affairs** — Course registration, exam timetables, semester results, GPA/transcripts
* **Network Support** — Campus Wi-Fi connectivity, slow speeds, unstable internet connections

### Group members
1. George Adebola Elizabeth 24/0105
2. Dalyop Pascal Dalyop 24/0369
3. Dike kachisieme Terence
       24/0829
4. Israel-Aja Nnanna Daniel
       24/2545
5. Folarin Oluwatodimu Adedotun 24/1020
6. Edoja Joel Okwegbe 
       24/0769
7. Naomi Kehinde Oyindamola 24/1537 
8. Davies Oluwafunmilade 24/0531
9. Ezennia Kenechukwu Rosesharon 24/0625
10. Falaiye Eniola Grace 24/0344

> **Note on Priority Assignment:** Ticket priority levels (`URGENT`, `HIGH`, `MEDIUM`, `LOW`) are assigned using deterministic keyword-matching rules rather than a trained ML classifier.

## Repository Structure

```text
campus-help-desk-ticket-sorter/
├── README.md
├── requirements.txt
└── notebooks/
    └── Campus_Help_Desk_Ticket_Sorter.ipynb
