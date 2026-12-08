# Host S3 Static Website Using CloudFront

## Scenario

An S3 bucket contains an HTML file. We want to host the static website and deliver it through Amazon CloudFront.

**Architecture:**

```text
          User Browser
               |
               |
           CloudFront
               |
               |
          Amazon S3
               |
          index.html
```

## Step 1: Create an S3 Bucket

1. Login to AWS Console.
2. Search for **S3**.
3. Click **Create bucket**.
4. Enter:
   - Bucket name: `naveen-static-website`
   - AWS Region: Select your preferred region.
5. Under Object Ownership, keep the default setting.
6. Under Block Public Access settings, keep all options enabled.
7. Click **Create bucket**.

## Step 2: Upload HTML File

1. Open the created S3 bucket.
2. Click **Upload**.
3. Click **Add files**.
4. Create or select an HTML file named `index.html`.

Example HTML:

```html
<!DOCTYPE html>
<html>
<head>
    <title>My Static Website</title>
</head>
<body>
    <h1>Welcome to My Website</h1>
    <p>Hosted using Amazon S3 and CloudFront.</p>
</body>
</html>
```

5. Upload the file.

## Step 3: Create CloudFront Distribution

1. Search for **CloudFront** in AWS Console.
2. Click **Create distribution**.
3. Under Origin domain:
   - Select your S3 bucket: `naveen-static-website`.
4. Under Origin access:
   - Select **Origin access control settings (recommended)**.
5. Click **Create new OAC**.
6. Enter:
   - Name: `naveen-s3-oac`
   - Signing behavior: Sign requests
   - Origin type: S3
7. Click **Create**.

## Step 4: Configure Default Cache Behavior

Configure the following:

| Setting | Value |
|---|---|
| Viewer protocol policy | Redirect HTTP to HTTPS |
| Allowed HTTP methods | GET, HEAD |
| Cache policy | CachingOptimized |
| Compress objects automatically | Yes |

Keep other settings at their defaults for this basic static website.

## Step 5: Configure Default Root Object

1. Go to the distribution settings.
2. Find **Default root object**.
3. Enter:

```text
index.html
```

4. Save the changes.

## Step 6: Update S3 Bucket Policy

1. Open your S3 bucket.
2. Go to **Permissions**.
3. Find **Bucket policy**.
4. CloudFront will show an option to copy the bucket policy after distribution creation.
5. Copy the generated policy.
6. Paste it into the S3 bucket policy editor.
7. Save the policy.

The policy allows the CloudFront distribution to access S3 objects through Origin Access Control (OAC).

**Important:** Keep S3 Block Public Access enabled. Do not make the bucket public.

## Step 7: Wait for CloudFront Deployment

1. Open CloudFront.
2. Select your distribution.
3. Check the distribution status.
4. Wait until status becomes **Deployed**.
5. Copy the Distribution domain name.

Example:

```text
d123456abcdef.cloudfront.net
```

## Step 8: Test the Website

Open the CloudFront domain in your browser:

```text
https://d123456abcdef.cloudfront.net
```

Expected result:

```text
Welcome to My Website

Hosted using Amazon S3 and CloudFront.
```

## Step 9: Update Website Content

1. Open the S3 bucket.
2. Upload a new version of `index.html`.
3. Replace the existing file.
4. Open CloudFront.
5. Select your distribution.
6. Go to **Invalidations**.
7. Click **Create invalidation**.
8. Enter:

```text
/*
```

9. Click **Create invalidation**.
10. Open the CloudFront URL again.

The updated website should appear after the invalidation completes.

## Final Architecture

```text
                  User
                   |
                   |
             HTTPS Request
                   |
                   v
             CloudFront
                   |
             Origin Access
                Control
                   |
                   v
              S3 Bucket
                   |
                index.html
                   |
                   v
             Static Website
```

## Important Concepts

- **S3:** Stores HTML, CSS, JavaScript and image files.
- **CloudFront:** CDN that delivers content from edge locations.
- **OAC:** Allows CloudFront to securely access private S3 bucket objects.
- **Default Root Object:** Opens `index.html` when users access the distribution root.
- **Invalidation:** Removes cached content so CloudFront fetches updated content from the origin.
- **HTTPS:** CloudFront provides HTTPS using its default distribution domain.

## Cleanup

1. Disable the CloudFront distribution and wait until it is disabled.
2. Delete the CloudFront distribution.
3. Empty the S3 bucket.
4. Delete the S3 bucket.

**Note:** CloudFront and S3 may incur charges depending on usage. Check your AWS billing.
