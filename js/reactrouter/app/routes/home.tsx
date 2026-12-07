// home.tsx: Home route with a loader
//
// Description:
// Home route with meta and a server loader whose typed data the component
// renders.
// This file is part of the React Router sample project. See app/routes.ts and
// README.md in this directory for setup and requirements.
//
// Author: id774 (More info: https://id774.net)
// Source Code: https://github.com/id774/sandbox
// License: The GPL version 3, or LGPL version 3 (Dual License).
// Contact: idnanashi@gmail.com

import { Link } from 'react-router';

// Generated per route by `react-router typegen` (and by the dev server), so
// loaderData below is typed from what the loader actually returns.
import type { Route } from './+types/home';

export function meta({}: Route.MetaArgs) {
  return [{ title: 'Home' }, { name: 'description', content: 'React Router sample' }];
}

// Runs on the server before the component renders. The return value is
// serialised into the HTML and handed to the component.
export async function loader({ request }: Route.LoaderArgs) {
  const url = new URL(request.url);
  const res = await fetch('https://jsonplaceholder.typicode.com/users');
  if (!res.ok) throw new Response('upstream failed', { status: 502 });

  const users = (await res.json()) as { id: number; name: string }[];
  return { users: users.slice(0, 5), greeting: url.searchParams.get('name') ?? 'world' };
}

// The default export is the component. loaderData comes in as a prop. The
// useLoaderData() hook still works and is what nested components use.
export default function Home({ loaderData }: Route.ComponentProps) {
  return (
    <main>
      <h1>Hello, {loaderData.greeting}</h1>

      <ul>
        {loaderData.users.map((user) => (
          <li key={user.id}>{user.name}</li>
        ))}
      </ul>

      <Link to="/notes">notes</Link>
    </main>
  );
}

// Catches anything thrown by the loader or the component below it.
export function ErrorBoundary({ error }: Route.ErrorBoundaryProps) {
  return <p role="alert">{error instanceof Error ? error.message : 'unknown error'}</p>;
}
