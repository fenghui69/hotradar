// import dotenv from "dotenv";
import "dotenv/config";
import { PrismaBetterSqlite3 } from "@prisma/adapter-better-sqlite3";
import { PrismaClient } from "../generated/prisma/client";

// dotenv.config({
//     path:"../.env"
// });

const connectionString = `${process.env.DATABASE_URL}`;
console.log("connectionString", PrismaClient, connectionString);

const adapter = new PrismaBetterSqlite3({ url: connectionString });
const prisma = new PrismaClient({ adapter });
// prisma.$connect().then(() => {
//     console.log("Database connected successfully.");
// }).catch((error) => {
//     console.error("Database connection error:", error);
//     process.exit(1);
// });

// async function main() {
//   const allSettings = await prisma.setting.findMany();
//   console.log('All settings:', JSON.stringify(allSettings, null, 2))
// }

// main()
//   .then(async () => {
//     await prisma.$disconnect()
//   })
//   .catch(async (e) => {
//     console.error(e)
//     await prisma.$disconnect()
//     process.exit(1)
//   })
export { prisma };




// export const prisma = new PrismaClient();
