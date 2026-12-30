import { cookies } from "next/headers";

import { API_ORIGIN } from "@/lib/api";

const ERRORS: Record<string, string> = {
  declined: "The Google sign-in was not finished. Nothing was changed.",
  expired:
    "That sign-in took too long or started in another browser. Start again.",
  rejected: "Google could not confirm that sign-in. Start again.",
  taken:
    "That email already belongs to another Google account here. Use that account.",
  unavailable:
    "Sign-in is not working right now. Wait a moment, then try again.",
  unverified:
    "Google has not verified the email of that account. Use another account.",
};

async function read<T>(path: string): Promise<T | null> {
  try {
    const answer = await fetch(`${API_ORIGIN}${path}`, {
      headers: { cookie: (await cookies()).toString() },
      cache: "no-store",
      signal: AbortSignal.timeout(5_000),
    });
    return answer.ok ? ((await answer.json()) as T) : null;
  } catch {
    return null;
  }
}

export default async function Login({
  searchParams,
}: {
  searchParams: Promise<{
    error?: string | string[];
    next?: string | string[];
  }>;
}) {
  const { error, next } = await searchParams;
  const [options, user] = await Promise.all([
    read<{ google: boolean; agent: boolean }>("/api/auth/options"),
    read<{ email: string }>("/api/auth/session"),
  ]);
  const query =
    typeof next === "string" ? `?next=${encodeURIComponent(next)}` : "";
  const problem = options
    ? error && (ERRORS[String(error)] ?? ERRORS.unavailable)
    : ERRORS.unavailable;

  if (user) {
    return (
      <main>
        <h1>Signed in</h1>
        <p>{user.email}</p>
        <form method="post" action="/api/auth/sign-out">
          <button>Sign out</button>
        </form>
      </main>
    );
  }
  return (
    <main>
      <h1>Sign in to {"{{title}}"}</h1>
      {problem ? <p role="alert">{problem}</p> : null}
      {options?.google ? (
        <p>
          <a href={`/api/auth/google${query}`}>Continue with Google</a>
        </p>
      ) : null}
      {options?.agent ? (
        <form method="post" action={`/api/auth/agent${query}`}>
          <button>Sign in as local agent</button>
        </form>
      ) : null}
    </main>
  );
}
