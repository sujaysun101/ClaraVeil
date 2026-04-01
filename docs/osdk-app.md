# External Dashboard Setup

The external dashboard is a read-only OSDK React app for auditors, program officers, and stakeholders without Foundry access.

## Environment Variables

Create `.env.local` in `apps/external-dashboard`:

```bash
VITE_FOUNDRY_CLIENT_ID=your-client-id
VITE_FOUNDRY_API_URL=https://your-stack.palantirfoundry.com
```

## OSDK Package

Generate or install your organization's OSDK package and update the import path in:

- `src/lib/foundryClient.ts`
- `src/types/ontology.ts`

The scaffold assumes a generated package name of `@claraveil/osdk`, which you should replace if your package name differs.

## Local Development

```bash
cd apps/external-dashboard
npm install
npm run dev
```

## Required Queries

- fetch all active contracts sorted by worst compliance score first
- fetch urgent POA&Ms expiring within 30 days
- subscribe to contract obligations in real time
- export dashboard state as JSON or CSV

## Pagination Rule

Never assume a single page contains all rows. Use the helper in `src/lib/foundryClient.ts`.

## Read-Only Boundary

This app must not mutate Foundry data. All updates stay in Workshop, AIP Logic, or agent actions.

