# Serverless Inventory API

I built a serverless REST API on Azure using Python, Terraform, and Azure API Management,
demonstrating cloud-native API architecture, infrastructure as code, and cost management
best practices.

This project went through several iterations of both the Python function code and the
Terraform configuration before reaching its final state. Troubleshooting and refinement
was done collaboratively with Claude AI.

In a production environment this architecture could support:

1. **E-commerce** — expose real-time stock levels to a storefront or marketplace and let Azure handle the scaling during peak traffic
2. **IoT reporting** — device telemetry and status updates could be ingested without having to pre-provision any infrastructure
3. **Microservices backend** — this pattern works well as one service in a larger application, with APIM sitting in front as the gateway
4. **Partner integrations** — external partners could hit the API with their own throttle limits and keys managed entirely through APIM
5. **Internal tooling** — low-volume operational workflows triggered from something like Logic Apps or Power Automate are a natural fit for this architecture

## Architecture

![Architecture diagram](serverless-diagram.png)

## Stack

- **Azure Functions** — Python 3.11, v2 programming model, consumption plan
- **Azure API Management** — API gateway, inbound policy, free tier product
- **Azure Cost Management** — budget alert at 80% actual and 100% forecasted
- **Terraform** — all infrastructure defined and deployed as code

## Endpoints

| Method | Path | Description |
|--------|------|-------------|
| GET | `/api/inventory` | Returns mock inventory data as JSON |

## Deploy

### Infrastructure
```bash
cd terraform
terraform init
terraform plan -out=tfplan
terraform apply "tfplan"
```

### Function App
```bash
cd ..
func azure functionapp publish inventoryapi-func
```

## Known Limitations

- **Rate limiting**: `rate-limit-by-key` is not supported on the APIM Consumption
  SKU. In production this would be implemented on Developer or Premium tier.
- **Static data**: The function returns hardcoded mock data. A production
  implementation would connect to a database backend via Managed Identity.
- **Direct Function URL**: The Function App is reachable directly, bypassing APIM.
  Production hardening would restrict traffic to APIM only.

## Future Improvements

- Remote Terraform state in Azure Storage Account
- Managed Identity for Function App authentication
- Cosmos DB or Azure SQL backend
- CI/CD pipeline via GitHub Actions
- APIM access restriction on Function App