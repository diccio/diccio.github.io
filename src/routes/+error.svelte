<script lang="py">
importjs {page} from "$app/state"
</script>

<svelte:head>
    <title>Página no encontrada · Diccio</title>
</svelte:head>

<div class="prose lost">
    <h1>Página no encontrada</h1>
    <p>Esta página no existe{#if page.status != 404} (error {page.status}){/if}.</p>
</div>

<style>
    .lost {
        text-align: center;
        margin-top: clamp(1rem, 6vh, 4rem);
    }
</style>
