# 📘 AWS CodeCommit Notes

## 🔹 What is AWS CodeCommit?
- AWS CodeCommit is a **fully managed source control service** hosted by AWS.
- It works just like GitHub but is designed for **private repositories**.
- Integrated with AWS services such as **CodePipeline** and **CodeBuild**.

---

## 🔹 Key Features
- **Git-based** → same commands as GitHub (`clone`, `commit`, `push`, `pull`).
- **Secure** → authentication via AWS IAM users/roles.
- **Scalable** → handles large repositories and binary files.
- **Integrated** → triggers AWS CI/CD pipelines automatically.

---

## 🔹 Setup Steps
1. **Create a repository** in the AWS Console → CodeCommit.
2. **Configure AWS CLI** with IAM credentials:
   ```bash
   aws configure
   ```
   It will ask
   ```bash
    AWS Access Key ID [None]: 
    AWS Secret Access Key [None]: 
    Default region name [None]: 
    Default output format [None]: 
   ```
   After configuring CLI on local
   - Go to AWS Console and create repository under Code commit
   - Create IAM user and attach AWSCodeCommitPowerUser policy
   - and also create API key to access code commit from local
   - here use IAM user for security purpose dont use root
   - Copy the https url of created repository under code commit and do the clone on local terminal
   - It will ask git credentials enter API key name and password that we created for IAM user
   - finally you will get empty respository cloned on to our local
   - do the git config
   ```
   git config --global user.name "naveen"
   git config --global user.email "naveen@123.com"
   ```
   - create some files, commit it and push to the main
   - At last check the files which we pushed from local are reflecting on aws code commit console.

   ## DisAdvantages of Code Commit
   - Feature Limitations
   - Complex Setup & Learning Curve
   - Less integrations with external tools
   - Platform Risk
   
   
   
