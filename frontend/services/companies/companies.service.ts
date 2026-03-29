import api from "../api.service";
import { Company, PaginatedResponse } from "@/types";

export const getCompanies = async (): Promise<PaginatedResponse<Company>> => {
  try {
    const response = await api.get("/companies/");
    return response.data;
  } catch (error) {
    console.error("Error fetching companies:", error);
    throw error;
  }
};
