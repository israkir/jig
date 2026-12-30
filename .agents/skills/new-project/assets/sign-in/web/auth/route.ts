import type { NextRequest } from "next/server";

import { API_ORIGIN } from "@/lib/api";

/** Passes a sign-in step to the API, and its redirect and cookies back to the browser. */
async function pass(request: NextRequest): Promise<Response> {
  const headers = new Headers();
  for (const name of ["cookie", "origin"]) {
    const value = request.headers.get(name);
    if (value) headers.set(name, value);
  }
  let answer: Response;
  try {
    answer = await fetch(
      `${API_ORIGIN}${request.nextUrl.pathname}${request.nextUrl.search}`,
      {
        method: request.method,
        headers,
        redirect: "manual",
        cache: "no-store",
        signal: AbortSignal.timeout(20_000),
      },
    );
  } catch {
    return new Response(null, {
      status: 303,
      headers: { location: "/login?error=unavailable" },
    });
  }
  const passed = new Headers({ "cache-control": "no-store" });
  for (const name of ["content-type", "location"]) {
    const value = answer.headers.get(name);
    if (value) passed.set(name, value);
  }
  for (const cookie of answer.headers.getSetCookie())
    passed.append("set-cookie", cookie);
  return new Response(answer.body, { status: answer.status, headers: passed });
}

export { pass as GET, pass as POST };
