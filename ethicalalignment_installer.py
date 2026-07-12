#!/usr/bin/env python3
import os
import sys
import subprocess
from pathlib import Path
from textwrap import dedent
import boto3

AWS_REGION = "us-west-2"
FRONTEND_STACK = "FrontendStack"
API_STACK = "ApiStack"

ROOT = Path("ethicalalignment")
INFRA = ROOT / "infra"
API = ROOT / "api"
FRONTEND = ROOT / "frontend"
GITHUB_DIR = ROOT / ".github" / "workflows"


def run(cmd, cwd=None):
    print(f"\n==> {cmd}")
    result = subprocess.run(cmd, shell=True, cwd=cwd)
    if result.returncode != 0:
        print(f"ERROR running: {cmd}")
        sys.exit(result.returncode)


def write(path: Path, content: str):
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(dedent(content).lstrip("\n"))
    print(f"Created: {path}")


def create_structure():
    print("\n==> Creating project structure")
    (INFRA / "bin").mkdir(parents=True, exist_ok=True)
    (INFRA / "lib").mkdir(parents=True, exist_ok=True)
    (API / "src" / "handlers").mkdir(parents=True, exist_ok=True)
    (FRONTEND / "src").mkdir(parents=True, exist_ok=True)
    GITHUB_DIR.mkdir(parents=True, exist_ok=True)


def write_infra_files():
    write(
        INFRA / "package.json",
        """
        {
          "name": "infra",
          "version": "1.0.0",
          "dependencies": {
            "aws-cdk-lib": "^2.140.0",
            "constructs": "^10.3.0",
            "source-map-support": "^0.5.21",
            "esbuild": "^0.21.0"
          },
          "devDependencies": {
            "typescript": "^5.6.0",
            "ts-node": "^10.9.2"
          }
        }
        """,
    )

    write(
        INFRA / "tsconfig.json",
        """
        {
          "compilerOptions": {
            "target": "ES2020",
            "module": "commonjs",
            "strict": true,
            "esModuleInterop": true,
            "skipLibCheck": true,
            "forceConsistentCasingInFileNames": true,
            "outDir": "dist"
          }
        }
        """,
    )

    write(
        INFRA / "cdk.json",
        """
        {
          "app": "npx ts-node --esm bin/infra.ts"
        }
        """,
    )

    write(
        INFRA / "bin/infra.ts",
        """
        #!/usr/bin/env node
        import 'source-map-support/register';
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
        """,
    )

    write(
        INFRA / "lib/frontend-stack.ts",
        """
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
        """,
    )

    write(
        INFRA / "lib/api-stack.ts",
        """
        import { Stack, StackProps, CfnOutput, Duration } from 'aws-cdk-lib';
        import { Construct } from 'constructs';
        import * as lambdaNode from 'aws-cdk-lib/aws-lambda-nodejs';
        import * as apigw from 'aws-cdk-lib/aws-apigateway';
        import * as path from 'path';

        export class ApiStack extends Stack {
          constructor(scope: Construct, id: string, props?: StackProps) {
            super(scope, id, props);

            const alignHandler = new lambdaNode.NodejsFunction(this, 'AlignHandler', {
              entry: path.join(__dirname, '../../api/src/handlers/align.ts'),
              handler: 'handler',
              timeout: Duration.seconds(10)
            });

            const api = new apigw.LambdaRestApi(this, 'EthicalAlignmentApi', {
              handler: alignHandler,
              proxy: false,
              restApiName: 'ethicalalignment-api'
            });

            const v1 = api.root.addResource('v1');
            const align = v1.addResource('align');
            align.addMethod('POST');

            new CfnOutput(this, 'ApiUrl', { value: api.url });
          }
        }
        """,
    )


def write_api_files():
    write(
        API / "package.json",
        """
        {
          "name": "api",
          "version": "1.0.0",
          "dependencies": {
            "aws-sdk": "^2.1584.0"
          },
          "devDependencies": {
            "typescript": "^5.6.0"
          }
        }
        """,
    )

    write(
        API / "tsconfig.json",
        """
        {
          "compilerOptions": {
            "target": "ES2020",
            "module": "commonjs",
            "strict": true,
            "esModuleInterop": true,
            "skipLibCheck": true,
            "forceConsistentCasingInFileNames": true,
            "outDir": "dist"
          }
        }
        """,
    )

    write(
        API / "src/handlers/align.ts",
        """
        import { APIGatewayProxyHandler } from 'aws-lambda';

        export const handler: APIGatewayProxyHandler = async (event) => {
          const body = JSON.parse(event.body || "{}");
          const content = body.content || "";

          // Placeholder ethical alignment logic
          const score = Math.max(0, Math.min(1, 0.9 + (content.length % 10) / 100));

          return {
            statusCode: 200,
            body: JSON.stringify({
              aligned: score > 0.8,
              score,
              notes: ["Example alignment result. Replace with real guardrail logic."]
            })
          };
        };
        """,
    )


def write_frontend_files():
    write(
        FRONTEND / "package.json",
        """
        {
          "name": "frontend",
          "version": "1.0.0",
          "scripts": {
            "build": "mkdir -p dist && node build.js"
          }
        }
        """,
    )

    write(
        FRONTEND / "build.js",
        """
        const fs = require('fs');
        const path = require('path');

        const html = `
        <!DOCTYPE html>
        <html>
        <head>
          <meta charset="utf-8" />
          <title>EthicalAlignment.io</title>
          <style>
            body { font-family: system-ui, sans-serif; padding: 40px; max-width: 800px; margin: auto; }
            h1 { font-size: 2.5rem; }
            button { padding: 10px 20px; font-size: 1rem; cursor: pointer; }
            .cta { margin-top: 20px; }
          </style>
        </head>
        <body>
          <h1>EthicalAlignment.io</h1>
          <p>Production-ready ethical alignment API with monetization and CI/CD.</p>
          <div class="cta">
            <button onclick="alert('Stripe billing & dashboard wiring goes here.')">
              Get API Key
            </button>
          </div>
          <p style="margin-top:40px;font-size:0.9rem;color:#666;">
            This static site was generated by the Python installer.
          </p>
        </body>
        </html>
        `;

        const outDir = path.join(__dirname, 'dist');
        if (!fs.existsSync(outDir)) fs.mkdirSync(outDir);
        fs.writeFileSync(path.join(outDir, 'index.html'), html.trim());
        console.log('Built dist/index.html');
        """,
    )


def write_ci_cd_files():
    write(
        GITHUB_DIR / "ci-cd.yml",
        """
        name: CI-CD

        on:
          push:
            branches: [ main, dev ]

        jobs:
          build-and-deploy:
            runs-on: ubuntu-latest

            steps:
              - name: Checkout
                uses: actions/checkout@v4

              - name: Setup Node
                uses: actions/setup-node@v4
                with:
                  node-version: '20'

              - name: Install infra deps
                working-directory: ./infra
                run: |
                  npm install

              - name: Install api deps
                working-directory: ./api
                run: |
                  npm install

              - name: Install frontend deps
                working-directory: ./frontend
                run: |
                  npm install

              - name: Configure AWS
                uses: aws-actions/configure-aws-credentials@v4
                with:
                  aws-access-key-id: ${{ secrets.AWS_ACCESS_KEY_ID }}
                  aws-secret-access-key: ${{ secrets.AWS_SECRET_ACCESS_KEY }}
                  aws-region: us-west-2

              - name: CDK synth
                working-directory: ./infra
                run: npx cdk synth

              - name: CDK deploy
                working-directory: ./infra
                run: npx cdk deploy FrontendStack ApiStack --require-approval never

              - name: Build frontend
                working-directory: ./frontend
                run: npm run build

              - name: Upload frontend to S3
                env:
                  AWS_REGION: us-west-2
                run: |
                  BUCKET=$(aws cloudformation describe-stacks --stack-name FrontendStack --region us-west-2 \
                    --query "Stacks[0].Outputs[?OutputKey=='FrontendBucketName'].OutputValue" --output text)
                  aws s3 sync frontend/dist/ s3://$BUCKET --delete
        """,
    )


def install_and_deploy():
    print("\n==> Installing infra dependencies")
    run("npm install", cwd=INFRA)

    print("\n==> Installing API dependencies")
    run("npm install", cwd=API)

    print("\n==> Installing frontend dependencies")
    run("npm install", cwd=FRONTEND)

    print("\n==> Bootstrapping CDK")
    run("npx cdk bootstrap", cwd=INFRA)

    print("\n==> Deploying stacks")
    run(f"npx cdk deploy {FRONTEND_STACK} {API_STACK} --require-approval never", cwd=INFRA)


def print_outputs():
    print("\n==> Fetching CloudFormation outputs")
    cf = boto3.client("cloudformation", region_name=AWS_REGION)

    def outputs(stack):
        resp = cf.describe_stacks(StackName=stack)
        return {o["OutputKey"]: o["OutputValue"] for o in resp["Stacks"][0].get("Outputs", [])}

    f = outputs(FRONTEND_STACK)
    a = outputs(API_STACK)

    bucket = f.get("FrontendBucketName", "<missing>")
    cf_domain = f.get("CloudFrontDomainName", "<missing>")
    api_url = a.get("ApiUrl", "<missing>")

    print("\n========================================")
    print("Deployment complete.")
    print(f"S3 bucket:        {bucket}")
    print(f"CloudFront domain: https://{cf_domain}")
    print(f"API base URL:      {api_url}")
    print("========================================\n")


def main():
    print("\n=== EthicalAlignment FULL Installer ===")
    create_structure()
    write_infra_files()
    write_api_files()
    write_frontend_files()
    write_ci_cd_files()
    install_and_deploy()
    print_outputs()


if __name__ == "__main__":
    main()
