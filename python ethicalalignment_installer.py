#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path
import boto3
import time

# -----------------------------
# CONFIG
# -----------------------------
AWS_REGION = "us-west-2"
FRONTEND_STACK = "FrontendStack"
API_STACK = "ApiStack"

ROOT = Path("ethicalalignment")
INFRA = ROOT / "infra"
API = ROOT / "api"
FRONTEND = ROOT / "frontend"

# -----------------------------
# UTIL
# -----------------------------
def run(cmd, cwd=None):
    print(f"\n==> {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        print(f"ERROR running: {cmd}")
        sys.exit(result.returncode)

def write(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(content)
    print(f"Created: {path}")

# -----------------------------
# CREATE PROJECT STRUCTURE
# -----------------------------
def create_structure():
    print("\n==> Creating project folders")
    (ROOT).mkdir(exist_ok=True)
    (INFRA).mkdir(exist_ok=True)
    (API / "src" / "handlers").mkdir(parents=True, exist_ok=True)
    (FRONTEND / "src").mkdir(parents=True, exist_ok=True)

# -----------------------------
# WRITE FILES
# -----------------------------
def write_files():
    print("\n==> Writing CDK, API, and frontend files")

    # CDK init files
    write(INFRA / "package.json", """
{
  "name": "infra",
  "version": "1.0.0",
  "dependencies": {
    "aws-cdk-lib": "^2.140.0",
    "constructs": "^10.3.0"
  }
}
""")

    write(INFRA / "cdk.json", """
{
  "app": "npx ts-node --esm bin/infra.ts"
}
""")

    write(INFRA / "bin/infra.ts", """
#!/usr/bin/env node
import { App } from 'aws-cdk-lib';
import { FrontendStack } from '../lib/frontend-stack';
import { ApiStack } from '../lib/api-stack';

const app = new App();

new FrontendStack(app, 'FrontendStack', {
  env: { account: process.env.CDK_DEFAULT_ACCOUNT, region: 'us-west-2' }
});

new ApiStack(app, 'ApiStack', {
  env: { account: process.env.CDK_DEFAULT_ACCOUNT, region: 'us-west-2' }
});
""")

    write(INFRA / "lib/frontend-stack.ts", """
import { Stack, StackProps, CfnOutput } from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as s3 from 'aws-cdk-lib/aws-s3';
import * as cloudfront from 'aws-cdk-lib/aws-cloudfront';
import * as origins from 'aws-cdk-lib/aws-cloudfront-origins';

export class FrontendStack extends Stack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    const bucket = new s3.Bucket(this, 'FrontendBucket', {
      websiteIndexDocument: 'index.html',
      publicReadAccess: false
    });

    const distribution = new cloudfront.Distribution(this, 'FrontendDist', {
      defaultBehavior: { origin: new origins.S3Origin(bucket) },
      defaultRootObject: 'index.html'
    });

    new CfnOutput(this, 'FrontendBucketName', { value: bucket.bucketName });
    new CfnOutput(this, 'CloudFrontDomainName', { value: distribution.domainName });
  }
}
""")

    write(INFRA / "lib/api-stack.ts", """
import { Stack, StackProps, CfnOutput } from 'aws-cdk-lib';
import { Construct } from 'constructs';
import * as lambdaNode from 'aws-cdk-lib/aws-lambda-nodejs';
import * as apigw from 'aws-cdk-lib/aws-apigateway';

export class ApiStack extends Stack {
  constructor(scope: Construct, id: string, props?: StackProps) {
    super(scope, id, props);

    const handler = new lambdaNode.NodejsFunction(this, 'AlignHandler', {
      entry: '../api/src/handlers/align.ts',
      handler: 'handler'
    });

    const api = new apigw.LambdaRestApi(this, 'Api', {
      handler,
      proxy: false
    });

    const v1 = api.root.addResource('v1');
    const align = v1.addResource('align');
    align.addMethod('POST');

    new CfnOutput(this, 'ApiUrl', { value: api.url });
  }
}
""")

    # API handler
    write(API / "src/handlers/align.ts", """
export const handler = async (event) => {
  const body = JSON.parse(event.body || "{}");
  return {
    statusCode: 200,
    body: JSON.stringify({
      aligned: true,
      score: 0.95,
      notes: ["Ethical alignment successful"]
    })
  };
};
""")

    # Frontend
    write(FRONTEND / "package.json", """
{
  "name": "frontend",
  "version": "1.0.0",
  "scripts": {
    "build": "echo '<html><body><h1>EthicalAlignment.io</h1></body></html>' > dist/index.html"
  }
}
""")

# -----------------------------
# INSTALL & DEPLOY
# -----------------------------
def deploy():
    print("\n==> Installing CDK dependencies")
    run("npm install", cwd=INFRA)

    print("\n==> Installing frontend dependencies")
    run("npm install", cwd=FRONTEND)

    print("\n==> Bootstrapping CDK")
    run("npx cdk bootstrap", cwd=INFRA)

    print("\n==> Deploying stacks")
    run(f"npx cdk deploy {FRONTEND_STACK} {API_STACK} --require-approval never", cwd=INFRA)

# -----------------------------
# FETCH OUTPUTS
# -----------------------------
def print_outputs():
    cf = boto3.client("cloudformation", region_name=AWS_REGION)

    def outputs(stack):
        resp = cf.describe_stacks(StackName=stack)
        return {o["OutputKey"]: o["OutputValue"] for o in resp["Stacks"][0]["Outputs"]}

    f = outputs(FRONTEND_STACK)
    a = outputs(API_STACK)

    print("\n==============================")
    print("DEPLOYMENT COMPLETE")
    print("==============================")
    print("CloudFront:", f["CloudFrontDomainName"])
    print("API URL:", a["ApiUrl"])
    print("==============================")

# -----------------------------
# MAIN
# -----------------------------
def main():
    print("\n=== EthicalAlignment Installer ===")
    create_structure()
    write_files()
    deploy()
    print_outputs()

if __name__ == "__main__":
    main()
