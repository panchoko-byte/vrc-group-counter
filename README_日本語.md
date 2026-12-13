# VRChat Group Counter（めるぷらむ向け）

指定されたVRChatグループの `memberCount` をGitHub Actionsで取得し、GitHub Pagesで公開し、VRChatワールドのUdonSharpから読み込むためのスターター一式です。

対象グループID：
`grp_0b78cf5a-d558-44f4-b03c-1ce77d703ea9`

## 重要な仕様・注意点

- GitHub Actionsの定期実行は5分間隔です（GitHub側のスケジュール実行の最短間隔）。
- ワールド側の再取得間隔はUnity Inspectorで設定できます。初期値は60秒です。
- VRChatのグループ情報APIは `GET https://api.vrchat.cloud/api/1/groups/{groupId}` を使用し、レスポンスの `memberCount` を読みます。
- VRChat APIの仕様・利用条件・認証要件は変更される可能性があります。API利用規約とVRChatの案内を確認してから運用してください。
- `auth` Cookieはパスワード同等の機密情報です。チャット、Unity、ワールド、公開リポジトリのファイルに絶対に貼らないでください。
- GitHub Secretsに保存しても、Cookieが期限切れになれば再設定が必要です。自動再ログインはこのサンプルでは行いません。
- この方式はGitHub Pagesで人数を公開します。グループ人数は公開情報として表示する前提です。
- GitHub FreeでPagesを利用する場合は、通常、公開リポジトリを使う構成にしてください。コードやワークフローは公開されても、Actions Secretsの値は公開されません。
- 初回セットアップ後、GitHub Actionsの `workflow_dispatch` で手動実行し、PagesのURLで `group-count.txt` が表示できることを確認してください。

## 1. GitHubリポジトリを作る

1. GitHubにログインし、New repositoryを選びます。
2. Repository nameを `vrc-group-counter` などにします。
3. Publicを選び、Create repositoryを押します。
4. このZIPの中身をリポジトリのルートにアップロードしてCommitします。

## 2. 認証情報をGitHub Secretsに登録

1. リポジトリのSettingsを開きます。
2. Secrets and variables → Actions → New repository secretを開きます。
3. Nameに `VRCHAT_AUTH_COOKIE` と入力します。
4. ValueにはVRChatの `auth` Cookieの値だけを設定します（`auth=` は付けません）。
5. Add secretを押します。

Cookieの取得・管理は自分の責任で安全に行ってください。二段階認証のコードやパスワードをSecretsに入れないでください。Cookieそのものを他人に渡さないでください。

## 3. User-Agentを設定

Settings → Secrets and variables → Actions → Variables → New repository variableを開きます。

- Name: `VRCHAT_USER_AGENT`
- Value例: `MelpumGroupCounter/1.0 (contact: your-github-username)`

`your-github-username` は自分のGitHubユーザー名など、連絡先として識別できる値に置き換えてください。

## 4. GitHub Pagesを有効化

1. Repository Settings → Pagesを開きます。
2. Build and deploymentのSourceを `GitHub Actions` にします。
3. Actionsタブを開き、`Update VRChat group count and publish` を選びます。
4. Run workflowで手動実行します。
5. 成功したらSettings → Pagesに表示されるURLを確認します。
6. `https://<ユーザー名>.github.io/<リポジトリ名>/group-count.txt` を開き、人数と更新時刻が表示されることを確認します。

## 5. Unity / VRChatワールドへ導入

1. VRChat Creator CompanionでUdonSharp対応のWorldsプロジェクトを用意します。
2. `unity/VRChatGroupCounter.cs` をUnityのAssets内へコピーします。
3. ワールド内に表示用CanvasとTextMeshPro - Text (UI)を作ります。
4. 空のGameObjectを作り、`VRChatGroupCounter`を追加します。
5. `Count Url` にGitHub Pagesの `group-count.txt` URLをVRCUrlとして設定します。
6. `Display Text` に作成したTextMeshProUGUIを割り当てます。
7. Refresh Intervalは60秒を基本にします。
8. Unityでコンパイルエラーがないことを確認してから、VRChat SDKでBuild & Publishします。

## 6. 動作確認

- Actionsの実行ログで `Successfully fetched group memberCount` が出ること。
- GitHub Pagesの `group-count.txt` が更新されること。
- UnityのPlay Modeではなく、VRChatにアップロードしたテストワールドで実際の取得を確認すること。
- `401` はCookie不正・期限切れなど、`403` は権限・グループアクセス条件などが考えられます。
- GitHub Actionsが失敗した場合、前回成功時のPagesデータはそのまま残ります。

## 公式・参考ドキュメント

- VRChat String Loading: https://creators.vrchat.com/worlds/udon/string-loading/
- VRChat External URLs: https://creators.vrchat.com/worlds/udon/external-urls/
- GitHub Pages with Actions: https://docs.github.com/en/pages/getting-started-with-github-pages/configuring-a-publishing-source-for-your-github-pages-site
- GitHub Actions schedule: https://docs.github.com/en/actions/reference/workflows-and-actions/events-that-trigger-workflows

## 制限

これは導入用スターターキットです。こちらからあなたのGitHubアカウントへログインしたり、Secretsを登録したり、VRChatワールドをアップロードすることはできません。Unity SDKのバージョン差によって、UdonSharpコードの型・参照の調整が必要になる場合があります。
